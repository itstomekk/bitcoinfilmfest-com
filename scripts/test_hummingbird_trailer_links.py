import unittest
from pathlib import Path
from bs4 import BeautifulSoup


class HummingbirdTrailerLinksTest(unittest.TestCase):
    def test_built_page_has_official_video_links_without_fake_embed(self):
        page = Path(__file__).resolve().parents[1] / 'site/_site/cinema/films/hummingbird-bitcoin-jungle/index.html'
        soup = BeautifulSoup(page.read_text(encoding='utf-8'), 'html.parser')
        article = soup.select_one('article.cinema-profile')
        links = {a.get_text(' ', strip=True): a.get('href') for a in article.select('a')}
        self.assertEqual(links.get('Official trailer (1:53)'), 'https://hummingbirdfilm.com/assets/trailer_web.mp4')
        self.assertEqual(links.get('Sizzle reel (1:16)'), 'https://hummingbirdfilm.com/assets/sizzle_web.mp4')
        self.assertEqual(links.get('Teaser (1:39)'), 'https://hummingbirdfilm.com/assets/teaser_web.mp4')
        self.assertNotIn('If the embedded trailer does not load', article.get_text(' ', strip=True))


if __name__ == '__main__':
    unittest.main()
