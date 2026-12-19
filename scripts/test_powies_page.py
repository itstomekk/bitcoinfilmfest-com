from pathlib import Path
import unittest

ROOT = Path(__file__).parents[1]
PAGE = ROOT / "site" / "powies.md"


class PowiesArchivePageContractTests(unittest.TestCase):
    cases = ("PoWies 2025", "Archive.", "closed on 16 May 2025", "Sunday 25 May 2025",
             "Mempool", "StreetCyber", "Grand Prix", "Visual", "Identity",
             "David Ogilvy", "The 2025 terms and conditions")

    def setUp(self):
        self.source = PAGE.read_text(encoding="utf-8")

    def test_page_uses_shared_paper_screen_shell(self):
        for marker in ("layout: default", "permalink: /powies/", "screen: paper"):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.source)

    def test_page_keeps_archive_content(self):
        for marker in self.cases:
            with self.subTest(marker=marker):
                self.assertIn(marker, self.source)

    def test_page_has_no_submission_or_countdown_ui(self):
        self.assertNotRegex(self.source, r"<(?:html|head|body|footer|form|input|button|script|style)\b")
        for banned in ("countdown", "Deadline to Submit"):
            with self.subTest(banned=banned):
                self.assertNotIn(banned.lower(), self.source.lower())

    def test_every_local_asset_exists(self):
        import re
        refs = re.findall(r"\{\{\s*'(/assets/images/powies/[^']+)'\s*\|\s*relative_url\s*\}\}", self.source)
        self.assertGreaterEqual(len(refs), 10)
        for url in refs:
            path = ROOT / "site" / url.lstrip("/")
            with self.subTest(asset=url):
                self.assertTrue(path.is_file(), f"missing asset {path}")


if __name__ == "__main__":
    unittest.main()
