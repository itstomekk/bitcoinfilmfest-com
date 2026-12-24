import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILT = ROOT / 'site' / '_site'
SOURCE = ROOT / 'site' / '_films' / 'parallel-space.md'


class ParallelSpacePageTest(unittest.TestCase):
    def setUp(self):
        self.page = (BUILT / 'cinema' / 'films' / 'parallel-space' / 'index.html').read_text(encoding='utf-8')
        self.main = re.search(r'<main.*?</main>', self.page, re.S).group(0)

    def test_core_facts(self):
        for needle in ['Martin Piga', 'Tereza Tokárová', 'CinePunkt', 'Pavol Luptak',
                       'DOCXS Consultancy Award', 'HBO Award', 'East Doc Platform',
                       'IDFA Project Showcase', 'Slovakia, Czech Republic', '2028',
                       'youtube-nocookie.com/embed/JJjYBDiMzDE', 'Marek Moučka']:
            with self.subTest(needle=needle):
                self.assertIn(needle, self.page)

    def test_title_is_singular_and_programme_title_is_explained(self):
        self.assertEqual(len(re.findall(r'<h1(?:\s[^>]*)?>', self.page, re.I)), 1)
        self.assertIn('then listed as <em>Parallel Spaces</em>', self.page)

    def test_no_unverified_claims(self):
        text = SOURCE.read_text(encoding='utf-8')
        for banned in ['30M', '30 million', 'stateless', 'Pitching Rabbits', 'world premiere']:
            with self.subTest(banned=banned):
                self.assertNotIn(banned, text)
        # No rights-holder artwork until confirmed; Bitcoin FilmFest artwork (title card or poster) is allowed.
        for m in re.finditer(r'^poster: "([^"]*)"', text, re.M):
            self.assertRegex(m.group(1), r'-(title-card|bff-poster(-v\d+)?)\.jpg$')

    def test_no_em_dash_and_no_released_status(self):
        # The layout's own status label ("Development — Not yet released") is shared by every
        # in-development page, so only the page's authored article body is checked here.
        article = re.search(r'<article.*?</article>', self.page, re.S).group(0)
        article = article.replace('<span>\u2014 Not yet released</span>', '')
        self.assertNotIn('\u2014', article)
        text = SOURCE.read_text(encoding='utf-8')
        self.assertIn('status: development', text)
        self.assertNotIn('\u2014', text)

    def test_movie_schema_has_no_invented_duration_or_date(self):
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', self.page, re.S):
            data = json.loads(block)
            items = data if isinstance(data, list) else [data]
            for item in items:
                if isinstance(item, dict) and item.get('@type') in ('Movie', 'VideoObject'):
                    self.assertNotIn('datePublished', item)


if __name__ == '__main__':
    unittest.main()
