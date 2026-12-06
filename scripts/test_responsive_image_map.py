"""The responsive image map matches the files on disk and the templates use it."""
import unittest
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
MAP = yaml.safe_load((SITE / "_data" / "responsive_images.yml").read_text(encoding="utf-8"))


class ResponsiveImageMap(unittest.TestCase):
    def test_map_is_not_empty_and_covers_the_heavy_pages(self):
        self.assertGreater(len(MAP), 500)
        for needle in ("/23/23-assets/gallery/", "/25/25-assets/", "/assets/images/cinema/films/"):
            self.assertTrue(any(k.startswith(needle) for k in MAP), needle)

    def test_every_entry_has_real_smaller_variants_and_the_original_last(self):
        for original, cands in MAP.items():
            with self.subTest(original=original):
                src = SITE / original.lstrip("/")
                self.assertTrue(src.is_file())
                self.assertGreaterEqual(len(cands), 2)
                widths = [c["w"] for c in cands]
                self.assertEqual(widths, sorted(widths))
                self.assertEqual(cands[-1]["path"], original)
                with Image.open(src) as im:
                    self.assertEqual(im.width, cands[-1]["w"])
                for c in cands[:-1]:
                    f = SITE / c["path"].lstrip("/")
                    self.assertTrue(f.is_file(), c["path"])
                    self.assertLess(f.stat().st_size, src.stat().st_size)
                    with Image.open(f) as im:
                        self.assertEqual(im.width, c["w"])

    def test_templates_use_the_map(self):
        for rel, needle in (
            ("_layouts/film.html", "responsive-attrs.html path=page.poster"),
            ("_layouts/film.html", "responsive-attrs.html path=still.path"),
            ("_includes/cinema-row.html", "responsive-attrs.html path=row.poster"),
            ("23.md", "responsive-attrs.html path=photo.path"),
            ("bff25.md", "responsive-attrs.html path=photo.path"),
        ):
            with self.subTest(file=rel, needle=needle):
                self.assertIn(needle, (SITE / rel).read_text(encoding="utf-8"))
        self.assertTrue((SITE / "_includes/responsive-attrs.html").is_file())


if __name__ == "__main__":
    unittest.main()
