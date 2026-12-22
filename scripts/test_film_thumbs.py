"""Every poster on /cinema/films/ has a fresh, light thumbnail."""
import hashlib
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_film_thumbs import OUT, SITE, list_images  # noqa: E402


class FilmThumbsTest(unittest.TestCase):
    def test_every_list_poster_has_a_current_thumbnail(self):
        manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
        for source in list_images():
            stem = Path(source).name.split(".")[0]
            with self.subTest(source=source):
                entry = manifest.get(stem)
                self.assertIsNotNone(entry, "run scripts/build_film_thumbs.py")
                digest = hashlib.sha1((SITE / source.lstrip("/")).read_bytes()).hexdigest()
                self.assertEqual(entry["sha1"], digest, "run scripts/build_film_thumbs.py")
                self.assertLess((OUT / f"{stem}-200.webp").stat().st_size, 40_000)
                self.assertLess((OUT / f"{stem}-320.webp").stat().st_size, 80_000)


if __name__ == "__main__":
    unittest.main()
