"""Regression checks for the Crypto Castle comedy profile."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'site/_site/cinema/films/the-crypto-castle/index.html'


class CryptoCastleProfileTest(unittest.TestCase):
    def test_built_profile_has_verified_comedy_and_no_conflated_claims(self):
        html = PAGE.read_text(encoding='utf-8')
        for text in ('Viv Ford', 'Comedy series', '2015', 'San Francisco',
                     'https://cryptocastle.show', 'https://vivford.com/',
                     '"@type": "TVSeries"', 'content="video.tv_show"'):
            self.assertIn(text, html)
        for text in ('Rory Johnston', 'ZDF/Arte', '2020-11-16',
                     '45 min per episode', 'the-crypto-castle-trailer',
                     'Documentary Series', 'German television'):
            self.assertNotIn(text, html)
        self.assertNotIn('Screenings and festivals', html)
        self.assertNotIn('Bitcoin FilmFest 2026 official-selection artwork', html)


if __name__ == '__main__':
    unittest.main()
