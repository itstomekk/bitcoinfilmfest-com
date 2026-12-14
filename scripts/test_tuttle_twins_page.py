import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'site' / '_films' / 'tuttle-twins.md'
BUILT = ROOT / 'site' / '_site' / 'cinema' / 'films' / 'tuttle-twins' / 'index.html'


class TuttleTwinsPageTest(unittest.TestCase):
    def setUp(self):
        self.src = SOURCE.read_text(encoding='utf-8')
        self.page = BUILT.read_text(encoding='utf-8') if BUILT.exists() else ''

    def test_old_unverified_claims_are_gone(self):
        for banned in ['Libertas Media', 'tuttle-twins-trailer', 'DVD', 'Voice cast - animated series',
                       'January 1, 2023', 'Libertarian educational platforms']:
            with self.subTest(banned=banned):
                self.assertNotIn(banned, self.src)

    def test_core_facts(self):
        for needle in ['Angel Studios', 'Harmon Brothers', 'Connor Boyack', 'Daniel Harmon',
                       'Bitcoin and the Beast', 'A Bitcoin Bash & Corrupted Cash', 'Swan Bitcoin',
                       '2021-06-30', 'https://www.angel.com/watch/tuttle-twins']:
            with self.subTest(needle=needle):
                self.assertIn(needle, self.src)

    def test_no_em_dash_in_source(self):
        self.assertNotIn('\u2014', self.src)

    def test_no_fake_trailer_in_built_page(self):
        if self.page:
            self.assertNotIn('tuttle-twins-trailer', self.page)
            self.assertEqual(len(re.findall(r'<h1(?:\s[^>]*)?>', self.page, re.I)), 1)


if __name__ == '__main__':
    unittest.main()
