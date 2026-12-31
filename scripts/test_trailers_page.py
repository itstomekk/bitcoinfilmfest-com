from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TrailersPageTest(unittest.TestCase):
    def setUp(self):
        self.data = (ROOT / "site/_data/trailers.yml").read_text(encoding="utf-8")
        self.ids = re.findall(r'^- id: "([\w-]{11})"', self.data, re.M)

    def test_ids_are_unique_and_film_pages_exist(self):
        self.assertEqual(len(self.ids), len(re.findall(r"^- id:", self.data, re.M)))
        self.assertEqual(len(self.ids), len(set(self.ids)))
        for slug in re.findall(r"^  film: (\S+)", self.data, re.M):
            self.assertTrue((ROOT / "site/_films" / f"{slug}.md").is_file(), slug)

    def test_built_page_lists_every_trailer(self):
        html = (ROOT / "site/_site/cinema/trailers/index.html").read_text(encoding="utf-8")
        for video in self.ids:
            self.assertIn(f"https://www.youtube-nocookie.com/embed/{video}", html)


if __name__ == "__main__":
    unittest.main()
