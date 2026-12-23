#!/usr/bin/env python3
"""Small WebP copies of the list posters shown on /cinema/films/.

Run after adding or replacing a film poster:  python scripts/build_film_thumbs.py
Writes <stem>-200.webp and <stem>-320.webp plus manifest.json (source hashes),
which scripts/test_film_thumbs.py uses to catch stale copies. Needs Pillow and PyYAML.
"""
import hashlib
import json
from pathlib import Path

import yaml
from PIL import Image, ImageOps

SITE = Path(__file__).resolve().parents[1] / "site"
OUT = SITE / "assets/images/cinema/films-db/thumbs"


def list_images():
    """The image each row uses: list_poster, then poster, then the first still."""
    for path in sorted((SITE / "_films").glob("*.md")):
        data = yaml.safe_load(path.read_text(encoding="utf-8").split("---")[1])
        source = data.get("list_poster") or data.get("poster")
        if not source and data.get("stills"):
            source = data["stills"][0].get("path")
        if source:
            yield source


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest, keep = {}, {"manifest.json"}
    for source in list_images():
        src = SITE / source.lstrip("/")
        stem = src.name.split(".")[0]
        if stem in manifest and manifest[stem]["source"] != source:
            raise SystemExit(f"two posters share the name {stem}")
        manifest[stem] = {"source": source, "sha1": hashlib.sha1(src.read_bytes()).hexdigest()}
        image = Image.open(src).convert("RGB")
        for width in (200, 320):
            name = f"{stem}-{width}.webp"
            keep.add(name)
            ImageOps.fit(image, (width, width * 3 // 2), Image.LANCZOS).save(
                OUT / name, "WEBP", quality=70, method=6
            )
    for old in OUT.iterdir():
        if old.name not in keep:
            old.unlink()
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(manifest)} posters -> {OUT}")


if __name__ == "__main__":
    main()
