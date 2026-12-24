"""Responsive archive artwork keeps original fallbacks and real width candidates."""
import re
import unittest
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    '24.md': ['bff24-poster.png', 'bitcoiners.png', 'death-athletic.png'],
    '23.md': ['bff23-community.png'],
}

class ResponsiveArchiveImages(unittest.TestCase):
    def test_bff23_hero_uses_responsive_background_with_original_fallback(self):
        css = (ROOT / 'site/assets/css/cinema-frame.css').read_text(encoding='utf-8')
        self.assertIn('bff23-community-1280w.jpg', css)
        self.assertIn('image-set(', css)

    def test_artwork_has_valid_responsive_candidates_and_original_fallback(self):
        for page, images in CASES.items():
            text = (ROOT / 'site' / page).read_text(encoding='utf-8')
            for name in images:
                with self.subTest(page=page, image=name):
                    tags = re.findall(r'<img\b[^>]+>', text)
                    tag = next(t for t in tags if name in t)
                    self.assertRegex(tag, r'\bsrc="[^\"]*' + re.escape(name))
                    match = re.search(r'\bsrcset="([^"]+)"', tag)
                    self.assertIsNotNone(match, name)
                    self.assertIn('sizes=', tag)
                    candidates = re.findall(r"'(/[^']+)'\s*\|\s*relative_url\s*}}\s+(\d+)w", match.group(1))
                    self.assertGreaterEqual(len(candidates), 2)
                    for url, width in candidates:
                        path = ROOT / 'site' / url.lstrip('/')
                        self.assertTrue(path.is_file(), url)
                        with Image.open(path) as image:
                            self.assertEqual(image.width, int(width))

if __name__ == '__main__':
    unittest.main()
