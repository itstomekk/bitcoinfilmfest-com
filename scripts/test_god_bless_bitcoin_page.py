import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

BUILT = Path(__file__).resolve().parents[1] / 'site' / '_site'
FILM = '/cinema/films/god-bless-bitcoin/'
WATCH = 'https://www.godblessbitcoin.com/watch/'
YOUTUBE = 'https://www.youtube.com/watch?v=b4xuRZYLpgk'


class GodBlessBitcoinPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = BeautifulSoup((BUILT / FILM.strip('/') / 'index.html').read_text(encoding='utf-8'), 'html.parser')

    def test_hero_watch_links_point_to_the_free_film(self):
        watch = self.page.select_one('.cinema-hero a.cinema-watch')
        self.assertIsNotNone(watch)
        self.assertEqual(watch['href'], WATCH)
        self.assertIn('📺', watch.get_text())
        chips = {a.get_text(strip=True): a['href'] for a in self.page.select('.cinema-hero a.chip--platform')}
        self.assertEqual(chips, {'YouTube (free)': YOUTUBE, 'GodBlessBitcoin.com (free)': WATCH})
        where_to_watch = self.page.find('dt', string='Where to watch').find_next_sibling('dd')
        self.assertEqual({a['href'] for a in where_to_watch.select('a')}, {WATCH, YOUTUBE})

    def test_hero_metadata_and_trailer(self):
        self.assertEqual(self.page.select_one('.chip--runtime').get_text(' ', strip=True), '🕒 89 min')
        self.assertEqual(self.page.select_one('.chip--country').get_text(' ', strip=True), '🇺🇸 USA')
        poster = self.page.select_one('.cinema-hero-poster img')
        self.assertTrue(poster['alt'])
        poster_path = urlsplit(poster['src']).path.split('/assets/', 1)[1]
        self.assertTrue((BUILT / 'assets' / poster_path).is_file())
        trailer = self.page.select_one('.cinema-trailer-embed iframe')
        self.assertEqual(trailer['src'], 'https://www.youtube-nocookie.com/embed/iEvSScm3BmE')

    def test_credits_link_to_profiles_and_back(self):
        people = ('michal-siewierski', 'brian-estes', 'kelly-estes')
        links = self.page.select('.cinema-profile-meta a')
        for slug in people:
            with self.subTest(slug=slug):
                route = '/cinema/people/' + slug + '/'
                self.assertTrue(any(a['href'].endswith(route) for a in links))
                profile = (BUILT / route.strip('/') / 'index.html').read_text(encoding='utf-8')
                self.assertRegex(profile, re.escape(FILM))
