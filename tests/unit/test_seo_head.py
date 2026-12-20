# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/seo_head.py.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import seo_head

O = "https://themes.static-site-generator.com/research"
HEAD = (
    '<head><meta name="description" content="Written by the author.">'
    f'<link rel="alternate" hreflang="en-GB" href="{O}/about/index.html" />'
    f'<link rel="alternate" hreflang="x-default" href="{O}/about/index.html" />'
    '<meta property="og:description" content="Body text cut mid wo">'
    '<meta name="twitter:description" content="Body text cut mid wo">'
    '<meta property="og:type" content="article">'
    '<meta property="og:url" content="https://example.com/about/">'
    f'<link rel="canonical" href="{O}/about/"></head>'
)


class FixPage(unittest.TestCase):
    def test_alternates_point_at_canonical_urls(self) -> None:
        out = seo_head.fix_page(HEAD, home=False)
        self.assertNotIn("index.html", out)
        self.assertIn(f'hreflang="en-GB" href="{O}/about/"', out)

    def test_social_text_and_url_follow_the_page(self) -> None:
        out = seo_head.fix_page(HEAD, home=False)
        self.assertIn('og:description" content="Written by the author."', out)
        self.assertIn('twitter:description" content="Written by the author."', out)
        self.assertIn(f'og:url" content="{O}/about/"', out)
        self.assertIn('og:type" content="article"', out)

    def test_home_page_is_a_website(self) -> None:
        self.assertIn('og:type" content="website"', seo_head.fix_page(HEAD, home=True))

    def test_idempotent(self) -> None:
        once = seo_head.fix_page(HEAD, home=True)
        self.assertEqual(seo_head.fix_page(once, home=True), once)

    def test_home_detection(self) -> None:
        root = Path("/t")
        self.assertTrue(seo_head.is_home(root / "index.html", root))
        self.assertTrue(seo_head.is_home(root / "fr/index.html", root))
        self.assertFalse(seo_head.is_home(root / "about/index.html", root))


class Prune(unittest.TestCase):
    def test_removes_unreferenced_nested_files_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "about").mkdir()
            (root / "feeds").mkdir()
            for name in ("robots.txt", "sitemap.xml"):
                (root / name).write_text("x")
                (root / "about" / name).write_text("x")
            (root / "feeds" / "rss.xml").write_text("x")
            (root / "index.html").write_text('<link href="/research/feeds/rss.xml">')
            self.assertEqual(seo_head.prune(root), 2)
            self.assertTrue((root / "robots.txt").exists())
            self.assertTrue((root / "feeds" / "rss.xml").exists())
            self.assertFalse((root / "about" / "sitemap.xml").exists())


if __name__ == "__main__":
    unittest.main()
