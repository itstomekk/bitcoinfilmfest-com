import unittest
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1] / 'site' / '_site' / 'reel'

class NewsletterHeadingHierarchyTest(unittest.TestCase):
    def test_august_has_one_title_and_intro_is_paragraph(self):
        html = (ROOT / 'bitcoin-cinema-digest-august-2024' / 'index.html').read_text(encoding='utf-8')
        article = BeautifulSoup(html, 'html.parser').select_one('article.newsletter')
        self.assertEqual(len(article.select('h1')), 1)
        intro = article.find(string=lambda s: bool(s and 'The last issue of this summer' in s))
        self.assertIsNotNone(intro)
        self.assertEqual(intro.parent.name, 'p')

if __name__ == '__main__':
    unittest.main()
