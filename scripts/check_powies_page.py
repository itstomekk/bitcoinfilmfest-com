#!/usr/bin/env python3
"""Validate the PoWies 2025 archive page, its assets and its generated route."""
from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

REQUIRED_FRONT_MATTER = {
    "layout": "default",
    "permalink": "/powies/",
    "screen": "paper",
    "image": "/assets/images/powies/powies-2025-card.jpg",
}
REQUIRED_MARKERS = (
    "PoWies 2025",
    "Bitcoin-only advertising",
    "Archive.",
    "closed on 16 May 2025",
    "no longer accepted",
    "Sunday 25 May 2025",
    "14:00–16:30",
    "Kinoteka",
    "Warsaw",
    "$4,500",
    "$500",
    "$250",
    "$100",
    "Mempool",
    "StreetCyber",
    "Grand Prix",
    "Visual",
    "Identity",
    "Zack Mahoney",
    "Skyler Westby",
    "Selale Malkocoglu",
    "Guy Swann",
    "Daniela Goggel",
    "Max DeMarco",
    "JD",
    "Angor",
    "Cryptosteel",
    "IndeeHub",
    "Paywflash",
    "Unknown Certainty",
    "David Ogilvy",
    "The 2025 terms and conditions",
    "Original Work",
    "18 months",
)
FORBIDDEN_SOURCE = re.compile(
    r"<(?:html|head|body|nav|footer|script|style|form|input|button|iframe)\b", re.IGNORECASE
)
FORBIDDEN_LIVE_UI = (
    "Submissions Are Now Closed",
    "Deadline to Submit",
    "countdown",
    "type=\"email\"",
    "name=\"email\"",
)
LOCAL_REF = re.compile(r"\{\{\s*'(/assets/images/powies/[^']+)'\s*\|\s*relative_url\s*\}\}")
LOCAL_ASSET_URL = re.compile(r"^(?:/bitcoinfilmfest-com)?(/assets/images/powies/[^?#]+)")


class BuiltPageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[str] = []
        self.urls: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append(tag.lower())
        for name, value in attrs:
            if name.lower() in {"src", "href", "poster"} and value:
                self.urls.append(value)

    def handle_data(self, data: str) -> None:
        self.text.append(data)


def front_matter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\s*\n|\Z)", text, re.DOTALL)
    if not match:
        return {}
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        item = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if item:
            values[item.group(1)] = item.group(2).strip().strip("\"'")
    return values


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--skip-built", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    source_path = root / "site" / "powies.md"
    built_path = root / "site" / "_site" / "powies" / "index.html"
    site_dir = root / "site" / "_site"
    asset_dir = root / "site" / "assets" / "images" / "powies"
    failures: list[str] = []

    source = source_path.read_text(encoding="utf-8") if source_path.is_file() else ""
    if not source:
        failures.append(f"missing source page: {source_path}")
    meta = front_matter(source)
    for key, expected in REQUIRED_FRONT_MATTER.items():
        if meta.get(key) != expected:
            failures.append(f"front matter {key} must be {expected!r}; found {meta.get(key)!r}")
    if FORBIDDEN_SOURCE.search(source):
        failures.append("source contains standalone shell, form or script/style markup")
    for marker in REQUIRED_MARKERS:
        if marker not in source:
            failures.append(f"source missing marker: {marker}")
    for marker in FORBIDDEN_LIVE_UI:
        if marker.lower() in source.lower():
            failures.append(f"source still carries live submission UI or copy: {marker}")

    asset_files = sorted(p for p in asset_dir.rglob("*") if p.is_file()) if asset_dir.is_dir() else []
    asset_names = {p.name for p in asset_files}
    if not asset_files:
        failures.append(f"missing asset bundle: {asset_dir}")
    refs = LOCAL_REF.findall(source)
    if len(refs) < 10:
        failures.append(f"too few local image references: {len(refs)}")
    for url in refs:
        name = url.rsplit("/", 1)[-1]
        if name not in asset_names:
            failures.append(f"missing local asset referenced by source: {url}")

    if not args.skip_built:
        if not built_path.is_file():
            failures.append(f"missing built route: {built_path}")
        else:
            built = built_path.read_text(encoding="utf-8")
            parser = BuiltPageParser()
            parser.feed(built)
            parser.close()
            text = "".join(parser.text)
            if parser.tags.count("nav") != 1 or parser.tags.count("footer") != 1:
                failures.append(
                    f"built route expected one shared nav/footer; got {parser.tags.count('nav')}/{parser.tags.count('footer')}"
                )
            for marker in ("PoWies 2025", "Mempool", "StreetCyber", "Zack Mahoney", "David Ogilvy", "Archive."):
                if marker not in text:
                    failures.append(f"built route missing text: {marker}")
            for url in parser.urls:
                match = LOCAL_ASSET_URL.match(url)
                if match:
                    name = match.group(1).rsplit("/", 1)[-1]
                    if name not in asset_names:
                        failures.append(f"built route references missing asset: {url}")
                    if not (site_dir / match.group(1).lstrip("/")).is_file():
                        failures.append(f"built route asset is missing from _site: {url}")

    print(f"asset_count={len(asset_files)} local_refs={len(refs)}")
    if failures:
        for item in failures:
            print(f"FAIL: {item}", file=sys.stderr)
        return 1
    print("PoWies validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
