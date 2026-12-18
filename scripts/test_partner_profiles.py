import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree

from bs4 import BeautifulSoup


SITE = Path(__file__).resolve().parents[1] / 'site' / '_site'
PROFILES = {
    'filmweb': ('Filmweb', 'Film media', ('21%',), ('/23/', '/24/')),
    'arte': ('ARTE', 'Public broadcaster', ('ARTE France and IKO',), ('/cinema/films/the-satoshi-mystery/', '/23/')),
    'kinoteka': ('Kinoteka', 'Cinema venue', ('24–27 June 2027',), ('/23/', '/24/', '/25/', '/26/', '/27/')),
    'kino-amondo': ('Kino Amondo', 'Cinema venue', ('Żurawia 20',), ('/24/', '/25/', '/26/')),
}


def parse(path):
    return BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')


def link_paths(html):
    return {urlsplit(a['href']).path.removeprefix('/bitcoinfilmfest-com')
            for a in html.select('a[href]') if not urlsplit(a['href']).netloc}


class PartnerProfilesTest(unittest.TestCase):
    def test_profiles_render_and_are_discoverable(self):
        hub = link_paths(parse(SITE / 'cinema/companies/index.html'))
        human_map = link_paths(parse(SITE / 'sitemap/index.html'))
        xml_map = {urlsplit(el.text).path.removeprefix('/bitcoinfilmfest-com') for el in
                   ElementTree.parse(SITE / 'sitemap.xml').findall('.//{*}loc')}
        for slug, (title, kind, facts, related) in PROFILES.items():
            with self.subTest(slug=slug):
                route = f'/cinema/companies/{slug}/'
                path = SITE / route.strip('/') / 'index.html'
                self.assertTrue(path.is_file(), f'Missing profile route: {route}')
                page = parse(path)
                self.assertEqual([h.get_text(strip=True) for h in page.select('h1')], [title])
                profile = page.select_one('article.cinema-profile')
                text = profile.get_text(' ', strip=True)
                for fact in (*facts, kind):
                    self.assertIn(fact, text)
                self.assertTrue(profile.select('.cinema-sources a[href]'))
                self.assertTrue(set(related).issubset(link_paths(profile)))
                schema = [json.loads(s.string) for s in page.select('script[type="application/ld+json"]')]
                nodes = [node for document in schema for node in document.get('@graph', [document])]
                expected_type = 'MovieTheater' if kind == 'Cinema venue' else 'Organization'
                self.assertTrue(any(node.get('@type') == expected_type and node.get('name') == title
                                    for node in nodes))
                if slug == 'kinoteka':
                    hero = page.select_one('.cinema-venue-hero')
                    self.assertIsNotNone(hero, 'Kinoteka needs its header photo')
                    self.assertIn('kinoteka-header.jpg', hero['style'])
                    self.assertTrue((SITE / 'assets/images/cinema/companies/kinoteka-header.jpg').is_file())
                    credit = page.select_one('.cinema-photo-credit')
                    self.assertIn('CC BY-SA 4.0', credit.get_text())
                    self.assertTrue(credit.select('a[href*="commons.wikimedia.org"]'))
                    self.assertEqual(len(page.select('h1')), 1)
                    self.assertTrue(page.select('.profile-gallery-item img'), 'Kinoteka seats photo missing')
                    self.assertTrue((SITE / 'assets/images/cinema/companies/kinoteka-seats.jpg').is_file())
                if slug == 'kino-amondo':
                    self.assertIsNotNone(page.select_one('.cinema-venue-hero'))
                    self.assertTrue((SITE / 'assets/images/cinema/companies/kino-amondo-header.jpg').is_file())
                    self.assertIn('kinoamondo.pl', page.select_one('.cinema-photo-credit').get_text() + str(page.select_one('.cinema-photo-credit')))
                if slug == 'arte':
                    logo = page.select_one('figure.cinema-company-logo img')
                    self.assertIsNotNone(logo)
                    self.assertTrue((SITE / 'assets/images/cinema/companies/arte.png').is_file())
                self.assertNotIn('{{', text)
                self.assertIn(route, hub & human_map & xml_map)
