"""Real-browser geometry regression tests for the film profile hero.

Run with BFF_FILM_HERO_SITE pointing at a Jekyll build (the `_site` directory):

    BFF_FILM_HERO_SITE=C:/path/to/_site python -m unittest scripts/test_film_hero_layout.py

The bug these tests pin: `.cinema-hero-inner` is a two column grid `auto 1fr`, and the
poster `<figcaption>` (photo credit text) sized the `auto` column to its max-content width,
leaving the title column a sliver. `.cinema-hero` also had `max-height: 70vh` with
`overflow: hidden` and bottom-aligned content, so the overflowing title and synopsis were
cut off at the top. Each test measures real layout, so the HTML and CSS merely looking right
does not count.
"""
import functools
import http.server
import io
import math
import os
import socketserver
import statistics
import threading
import unittest

from PIL import Image, ImageChops

# (viewport width, viewport height) - phone, tablet, desktop are the required ones; the others
# cover the breakpoint edges.
REQUIRED_VIEWPORTS = [(390, 844), (768, 1024), (1280, 800)]
EDGE_VIEWPORTS = [(320, 640), (640, 900), (641, 900), (1024, 768)]

# Fixture films, chosen to cover each hero variant. `test_fixtures_cover_each_variant`
# asserts that they still do, so a content edit cannot silently hollow the tests out.
LONG_TITLE_POSTER = ['searching-for-satoshi', 'seeding-bitcoin-trezor-africa', 'cryptopia-bitcoin-future']
SHORT_TITLE_POSTER = ['hodl', 'bitcoiners']
POSTER_NAMED_IN_AUDIT = ['lekker-feeling', 'dare-to-dream-el-salvador']
NO_POSTER_STILLS_HERO = ['the-gimp-and-the-hitman', 'silk-road']  # `.cinema-hero`, no poster figure
NO_POSTER_MASTHEAD = ['bitcoin-cowboys-wyoming', 'bitcoin-rising-south-africa']  # `.page-masthead`

MEASURE_JS = """() => {
  const hero = document.querySelector('header.cinema-hero, header.page-masthead');
  if (!hero) return {error: 'no hero element'};
  const rect = (e) => { const r = e.getBoundingClientRect(); return {l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height}; };
  const hr = rect(hero);
  const h1 = hero.querySelector('h1');
  const poster = hero.querySelector('.cinema-hero-poster');
  const posterImg = hero.querySelector('.cinema-hero-poster img');
  const meta = hero.querySelector('.cinema-hero-meta');
  const out = {
    kind: hero.classList.contains('cinema-hero') ? 'cinema-hero' : 'page-masthead',
    hero: hr, vw: window.innerWidth, vh: window.innerHeight,
    docScrollWidth: document.documentElement.scrollWidth,
    heroScrollHeight: hero.scrollHeight, heroClientHeight: hero.clientHeight,
    heroOverflowY: getComputedStyle(hero).overflowY,
    titleText: h1 ? h1.textContent.trim() : '',
    titleLen: h1 ? h1.textContent.trim().length : 0,
    h1: h1 ? rect(h1) : null,
    hasPoster: !!poster,
    poster: poster ? rect(poster) : null,
    posterImg: posterImg ? Object.assign(rect(posterImg), {naturalWidth: posterImg.naturalWidth, complete: posterImg.complete}) : null,
    meta: meta ? rect(meta) : null,
    outside: [], overflowing: [],
  };
  // Every text-bearing leaf must sit fully inside the hero box and inside the viewport.
  hero.querySelectorAll('*').forEach((e) => {
    if (e.children.length || !e.textContent.trim()) return;
    const r = rect(e);
    const label = (e.className || e.tagName) + ': ' + e.textContent.trim().slice(0, 30);
    if (r.t < hr.t - 1 || r.b > hr.b + 1 || r.l < hr.l - 1 || r.r > hr.r + 1 || r.l < -1 || r.r > window.innerWidth + 1) {
      out.outside.push(label + ' [t=' + Math.round(r.t - hr.t) + ' b=' + Math.round(r.b - hr.b) + ' l=' + Math.round(r.l - hr.l) + ' r=' + Math.round(r.r - hr.r) + ']');
    }
    if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') {
      out.overflowing.push(label + ' [scrollW=' + e.scrollWidth + ' clientW=' + e.clientWidth + ']');
    }
  });
  return out;
}"""


def _intersects(a, b):
    return a['l'] < b['r'] - 1 and b['l'] < a['r'] - 1 and a['t'] < b['b'] - 1 and b['t'] < a['b'] - 1


class _QuietServer(socketserver.ThreadingTCPServer):
    daemon_threads = True
    allow_reuse_address = True

    def handle_error(self, request, client_address):  # aborted connections from page teardown
        pass


class _Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class FilmHeroLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        site = os.environ.get('BFF_FILM_HERO_SITE')
        if not site:
            raise unittest.SkipTest('Set BFF_FILM_HERO_SITE to the generated Jekyll site (_site)')
        if not os.path.isdir(os.path.join(site, 'cinema', 'films')):
            raise unittest.SkipTest('BFF_FILM_HERO_SITE has no cinema/films directory: ' + site)
        from playwright.sync_api import sync_playwright
        cls.site = site
        cls.server = _QuietServer(('127.0.0.1', 0), functools.partial(_Handler, directory=site))
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = 'http://127.0.0.1:%d' % cls.server.server_address[1]
        cls.play = sync_playwright().start()
        cls.browsers = {}
        for name in ('firefox', 'chromium'):
            try:
                cls.browsers[name] = getattr(cls.play, name).launch(headless=True)
            except Exception:  # engine not installed on this machine
                pass
        if not cls.browsers:
            cls.play.stop()
            cls.server.shutdown()
            raise unittest.SkipTest('No Playwright browser engine could be launched')
        cls.films = sorted(d for d in os.listdir(os.path.join(site, 'cinema', 'films'))
                           if os.path.isdir(os.path.join(site, 'cinema', 'films', d)))

    @classmethod
    def tearDownClass(cls):
        for b in cls.browsers.values():
            b.close()
        cls.play.stop()
        cls.server.shutdown()
        cls.server.server_close()

    # -- helpers -------------------------------------------------------------------------
    def _open(self, browser, slug, width, height):
        ctx = browser.new_context(viewport={'width': width, 'height': height}, reduced_motion='reduce')
        page = ctx.new_page()
        # Local files only: never wait on fonts or embeds from the network.
        page.route('**/*', lambda r: r.continue_() if r.request.url.startswith(self.base) else r.abort())
        page.goto('%s/cinema/films/%s/' % (self.base, slug), wait_until='load')
        page.add_style_tag(content='*{animation:none!important;transition:none!important}')
        return ctx, page

    def _check_geometry(self, d, label):
        self.assertNotIn('error', d, label)
        hero = d['hero']
        # 1. page does not scroll sideways
        self.assertLessEqual(d['docScrollWidth'], d['vw'], '%s: page scrolls horizontally' % label)
        # 2. no text clipped by the hero box or pushed outside it / the viewport
        self.assertEqual(d['outside'], [], '%s: text outside the hero box' % label)
        self.assertEqual(d['overflowing'], [], '%s: text overflowing its own box' % label)
        self.assertLessEqual(d['heroScrollHeight'], d['heroClientHeight'] + 1,
                             '%s: hero content (%s) taller than the hero box (%s), overflow-y=%s'
                             % (label, d['heroScrollHeight'], d['heroClientHeight'], d['heroOverflowY']))
        # 3. title column is not a sliver and the title is not absurdly tall
        h1 = d['h1']
        self.assertGreaterEqual(h1['w'], min(200, hero['w'] * 0.4),
                                '%s: title column squeezed to %.0fpx in a %.0fpx hero' % (label, h1['w'], hero['w']))
        self.assertLessEqual(h1['h'], d['vh'] * 0.5,
                             '%s: title %.0fpx tall in a %spx viewport' % (label, h1['h'], d['vh']))
        self.assertGreater(len(d['titleText']), 0, label)
        # 4. poster and text never overlap; poster column is as wide as the poster image
        if d['hasPoster']:
            self.assertFalse(_intersects(d['poster'], d['meta']), '%s: poster overlaps the text block' % label)
            img = d['posterImg']
            self.assertTrue(img['complete'] and img['naturalWidth'] > 0, '%s: poster image did not load' % label)
            self.assertGreaterEqual(img['w'], 100, '%s: poster rendered %.0fpx wide' % (label, img['w']))
            self.assertAlmostEqual(img['h'] / img['w'], 1.5, delta=0.05, msg='%s: poster aspect ratio' % label)
            self.assertLessEqual(d['poster']['w'], img['w'] + 2,
                                 '%s: poster figure (%.0fpx) wider than its image (%.0fpx): caption is sizing the column'
                                 % (label, d['poster']['w'], img['w']))

    def _check_clickable(self, page, label, poster_expected):
        """A control is only working if a real click would reach it, not the hero or the nav."""
        targets = ['.cinema-back']
        if poster_expected:
            targets.append('.cinema-hero-poster a')  # "Poster source" credit link, when the record has one
        for sel in targets:
            loc = page.locator(sel)
            if loc.count() == 0:
                continue
            loc.first.scroll_into_view_if_needed()
            hit = page.evaluate(
                """(sel) => { const e = document.querySelector(sel); const r = e.getBoundingClientRect();
                   const t = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
                   return {ok: !!t && (t === e || e.contains(t)), got: t ? (t.className || t.tagName) : null}; }""", sel)
            self.assertTrue(hit['ok'], '%s: %s is covered by %s' % (label, sel, hit['got']))
            loc.first.click(trial=True, timeout=3000)
        # the title itself must be reachable (not under the fixed nav or a stray layer)
        top = page.evaluate(
            """() => { const e = document.querySelector('header h1');
               e.scrollIntoView({block: 'center'});  // away from the fixed nav, which legitimately overlays the top edge
               const r = e.getBoundingClientRect();
               const t = document.elementFromPoint(r.left + Math.min(r.width / 2, 40), r.top + Math.min(r.height / 2, 10));
               return !!t && (t === e || e.contains(t)); }""")
        self.assertTrue(top, '%s: title is covered by another element' % label)

    def _run_fixture(self, slug, viewports, expect_poster=None, expect_kind=None):
        for engine, browser in self.browsers.items():
            for width, height in viewports:
                label = '%s @%d (%s)' % (slug, width, engine)
                with self.subTest(label):
                    ctx, page = self._open(browser, slug, width, height)
                    try:
                        d = page.evaluate(MEASURE_JS)
                        self._check_geometry(d, label)
                        if expect_poster is not None:
                            self.assertEqual(d['hasPoster'], expect_poster, label)
                        if expect_kind is not None:
                            self.assertEqual(d['kind'], expect_kind, label)
                        self._check_clickable(page, label, d['hasPoster'])
                    finally:
                        ctx.close()

    def test_every_film_text_contrast(self):
        """Measure actual backdrop pixels under every hero text block, at both widths.

        Hide text with visibility, not its containing box: chip backgrounds must remain
        visible. Text-node wrappers also give us line rectangles instead of sampling a
        large empty area to the right of short lines. Scroll long heroes in viewport-sized
        pieces so nothing below the fold is silently skipped.
        """
        browser = self.browsers.get('firefox') or next(iter(self.browsers.values()))
        failures = []
        for width, height in ((390, 844), (1280, 800)):
            ctx = browser.new_context(viewport={'width': width, 'height': height}, reduced_motion='reduce')
            page = ctx.new_page()
            page.route('**/*', lambda r: r.continue_() if r.request.url.startswith(self.base) else r.abort())
            try:
                for slug in self.films:
                    page.goto('%s/cinema/films/%s/' % (self.base, slug), wait_until='load')
                    page.add_style_tag(content='*{animation:none!important;transition:none!important}')
                    blocks = page.evaluate('''() => {
                      const hero = document.querySelector('header.cinema-hero, header.page-masthead');
                      const walker = document.createTreeWalker(hero, NodeFilter.SHOW_TEXT);
                      const nodes = [];
                      while (walker.nextNode()) {
                        const n = walker.currentNode;
                        if (n.textContent.trim() && (n.parentElement.closest('.cinema-hero-meta') ||
                            hero.classList.contains('page-masthead'))) nodes.push(n);
                      }
                      const canvas = document.createElement('canvas');
                      canvas.width = canvas.height = 1;
                      const c = canvas.getContext('2d');
                      return nodes.map((n, i) => {
                        const parent = n.parentElement;
                        c.clearRect(0, 0, 1, 1);
                        c.fillStyle = getComputedStyle(parent).color;
                        c.fillRect(0, 0, 1, 1);
                        const color = Array.from(c.getImageData(0, 0, 1, 1).data).slice(0, 3);
                        let opacity = 1;
                        for (let e = parent; e; e = e.parentElement) opacity *= +getComputedStyle(e).opacity;
                        const span = document.createElement('span');
                        span.dataset.contrastText = i;
                        n.replaceWith(span); span.appendChild(n);
                        span.style.visibility = 'hidden';
                        return {color, opacity, label: parent.className || parent.tagName};
                      });
                    }''')
                    self.assertTrue(blocks, slug + ': no hero text measured')
                    cache = {}
                    worst = float('inf')
                    for i, block in enumerate(blocks):
                        count = page.locator('[data-contrast-text="%d"]' % i).evaluate(
                            '(e) => e.getClientRects().length')
                        pixels = []
                        for line in range(count):
                            rect = page.locator('[data-contrast-text="%d"]' % i).evaluate('''(e, i) => {
                              let r = e.getClientRects()[i];
                              if (r.top < 100 || r.bottom > innerHeight - 20) {
                                scrollBy(0, r.top - 120);
                                r = e.getClientRects()[i];
                              }
                              return {left:r.left, right:r.right, top:r.top, bottom:r.bottom, y:scrollY};
                            }''', line)
                            key = rect['y']
                            if key not in cache:
                                cache[key] = Image.open(io.BytesIO(page.screenshot())).convert('RGB')
                            image = cache[key]
                            for y in range(max(0, math.ceil(rect['top'])), min(height, math.floor(rect['bottom'])), 3):
                                for x in range(max(0, math.ceil(rect['left'])), min(width, math.floor(rect['right'])), 3):
                                    bg = image.getpixel((x, y))
                                    fg = [block['opacity'] * c + (1 - block['opacity']) * b
                                          for c, b in zip(block['color'], bg)]
                                    def luminance(rgb):
                                        channels = [v / 255 for v in rgb]
                                        channels = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
                                                    for v in channels]
                                        return sum(a * b for a, b in zip(channels, (.2126, .7152, .0722)))
                                    a, b = luminance(fg), luminance(bg)
                                    pixels.append((max(a, b) + .05) / (min(a, b) + .05))
                        self.assertTrue(pixels, '%s @%d: no pixels for %s' % (slug, width, block['label']))
                        ratio = statistics.median(pixels)
                        worst = min(worst, ratio)
                        if ratio < 4.5:
                            failures.append('%s @%d %s %.2f' % (slug, width, block['label'], ratio))
                    print('CONTRAST %d %s %.2f' % (width, slug, worst), flush=True)
            finally:
                ctx.close()
        failed_films = {failure.split(' @')[0] for failure in failures}
        if failures:
            self.fail('%d distinct films failed (%d blocks):\n%s' %
                      (len(failed_films), len(failures), '\n'.join(failures)))

    def test_cinema_hero_unchanged_by_profile_scrim(self):
        browser = self.browsers.get('firefox') or next(iter(self.browsers.values()))
        for width, height in ((390, 844), (1280, 800)):
            with self.subTest(width=width):
                ctx = browser.new_context(viewport={'width': width, 'height': height}, reduced_motion='reduce')
                page = ctx.new_page()
                page.route('**/*', lambda r: r.continue_() if r.request.url.startswith(self.base) else r.abort())
                try:
                    page.goto(self.base + '/cinema/', wait_until='load')
                    page.add_style_tag(content='*{animation:none!important;transition:none!important;transform:none!important}')
                    hero = page.locator('.cinema-hero').first
                    before = Image.open(io.BytesIO(hero.screenshot())).convert('RGB')
                    removed = page.evaluate('''() => {
                      let count = 0;
                      for (const sheet of document.styleSheets) {
                        let rules;
                        try { rules = sheet.cssRules; } catch (_) { continue; }
                        for (let i = rules.length - 1; i >= 0; i--) {
                          const selector = rules[i].selectorText || '';
                          if (selector === '.cinema-profile .cinema-hero-meta' ||
                              selector === '.cinema-profile .cinema-hero-meta::before') {
                            sheet.deleteRule(i); count++;
                          }
                        }
                      }
                      return count;
                    }''')
                    self.assertEqual(removed, 2, 'profile scrim rules not found')
                    after = Image.open(io.BytesIO(hero.screenshot())).convert('RGB')
                    self.assertEqual(before.size, after.size)
                    self.assertIsNone(ImageChops.difference(before, after).getbbox())
                finally:
                    ctx.close()

    # -- tests ---------------------------------------------------------------------------
    def test_fixtures_cover_each_variant(self):
        """The named fixtures must still be the variants they claim to be."""
        engine, browser = next(iter(self.browsers.items()))
        for slug in LONG_TITLE_POSTER + SHORT_TITLE_POSTER + POSTER_NAMED_IN_AUDIT + NO_POSTER_STILLS_HERO + NO_POSTER_MASTHEAD:
            self.assertIn(slug, self.films, 'fixture film missing from the build: ' + slug)
        ctx, page = self._open(browser, LONG_TITLE_POSTER[0], 1280, 800)
        try:
            for slugs, poster, kind, longtitle in (
                    (LONG_TITLE_POSTER, True, 'cinema-hero', True),
                    (SHORT_TITLE_POSTER, True, 'cinema-hero', False),
                    (NO_POSTER_STILLS_HERO, False, 'cinema-hero', None),
                    (NO_POSTER_MASTHEAD, False, 'page-masthead', None)):
                for slug in slugs:
                    page.goto('%s/cinema/films/%s/' % (self.base, slug), wait_until='load')
                    d = page.evaluate(MEASURE_JS)
                    self.assertEqual((d['hasPoster'], d['kind']), (poster, kind), slug)
                    if longtitle is True:
                        self.assertGreaterEqual(d['titleLen'], 60, slug)
                    elif longtitle is False:
                        self.assertLessEqual(d['titleLen'], 12, slug)
        finally:
            ctx.close()

    def test_poster_hero_long_title(self):
        for slug in LONG_TITLE_POSTER:
            self._run_fixture(slug, REQUIRED_VIEWPORTS + EDGE_VIEWPORTS, expect_poster=True, expect_kind='cinema-hero')

    def test_poster_hero_short_title(self):
        for slug in SHORT_TITLE_POSTER:
            self._run_fixture(slug, REQUIRED_VIEWPORTS + EDGE_VIEWPORTS, expect_poster=True, expect_kind='cinema-hero')

    def test_poster_hero_titles_named_in_audit(self):
        for slug in POSTER_NAMED_IN_AUDIT:
            self._run_fixture(slug, REQUIRED_VIEWPORTS, expect_poster=True, expect_kind='cinema-hero')

    def test_hero_without_poster_figure(self):
        for slug in NO_POSTER_STILLS_HERO:
            self._run_fixture(slug, REQUIRED_VIEWPORTS + EDGE_VIEWPORTS, expect_poster=False, expect_kind='cinema-hero')

    def test_masthead_without_artwork(self):
        for slug in NO_POSTER_MASTHEAD:
            self._run_fixture(slug, REQUIRED_VIEWPORTS, expect_poster=False, expect_kind='page-masthead')

    def test_every_film_profile_at_required_widths(self):
        """Sweep the whole collection: a layout rule that only fits the fixtures is not a fix."""
        browser = self.browsers.get('firefox') or next(iter(self.browsers.values()))
        for width, height in REQUIRED_VIEWPORTS:
            ctx = browser.new_context(viewport={'width': width, 'height': height}, reduced_motion='reduce')
            page = ctx.new_page()
            page.route('**/*', lambda r: r.continue_() if r.request.url.startswith(self.base) else r.abort())
            try:
                for slug in self.films:
                    label = '%s @%d' % (slug, width)
                    with self.subTest(label):
                        page.goto('%s/cinema/films/%s/' % (self.base, slug), wait_until='load')
                        page.add_style_tag(content='*{animation:none!important;transition:none!important}')
                        self._check_geometry(page.evaluate(MEASURE_JS), label)
            finally:
                ctx.close()


if __name__ == '__main__':
    unittest.main()
