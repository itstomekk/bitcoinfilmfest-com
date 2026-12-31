"""A replaced original must get a fresh small copy, not keep the old picture."""
import importlib.util
import random
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageStat

SPEC = importlib.util.spec_from_file_location("mri", Path(__file__).with_name("make_responsive_images.py"))
mri = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mri)


def noisy(path, tint):
    rnd = random.Random(1)
    im = Image.new("RGB", (1600, 1000))
    im.putdata([tuple(min(255, c + rnd.randrange(60)) for c in tint) for _ in range(1600 * 1000)])
    im.save(path, "JPEG", quality=95)


class ReplacedOriginal(unittest.TestCase):
    def test_small_copy_follows_the_new_original(self):
        with tempfile.TemporaryDirectory() as tmp:
            mri.SITE = Path(tmp)
            src = Path(tmp) / "still.jpg"
            noisy(src, (180, 20, 20))
            mri.build("/still.jpg")
            small = Path(tmp) / "still-640w.jpg"
            self.assertTrue(small.is_file())
            noisy(src, (20, 20, 180))
            mri.build("/still.jpg")
            with Image.open(small) as im:
                red, _, blue = ImageStat.Stat(im.convert("RGB")).mean
            self.assertGreater(blue, red)


class StillsAreTargets(unittest.TestCase):
    def test_list_item_stills_are_collected(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            (site / "_films").mkdir()
            (site / "_data").mkdir()
            for name in ("bff23_gallery.yml", "bff25_gallery.yml"):
                (site / "_data" / name).write_text("", encoding="utf-8")
            for name in mri.STATIC_PAGES:
                (site / name).write_text("", encoding="utf-8")
            (site / "_films" / "a.md").write_text(
                'poster: "/assets/images/cinema/films/p.jpg"\nstills:\n'
                '  - path: "/assets/images/cinema/films/s.jpg"\n', encoding="utf-8")
            mri.SITE = site
            self.assertEqual(mri.collect(), ["/assets/images/cinema/films/p.jpg",
                                             "/assets/images/cinema/films/s.jpg"])


if __name__ == "__main__":
    unittest.main()
