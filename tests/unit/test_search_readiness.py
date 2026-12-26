# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/index_policy.py and scripts/seo_facts.py."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import index_policy
import readability_html
import seo_facts
from seo_audit import Page

HOST = "https://themes.static-site-generator.com/shop/"


def page(path: str, count: int, other: str = "") -> str:
    twin = f'<link rel="alternate" hreflang="fr" href="{HOST}{other}" />' if other else ""
    return (f'<html lang="en"><head><link rel="canonical" href="{HOST}{path}" />{twin}'
            f'<meta name="robots" content="index, follow" /></head><body><main><h1>x</h1>{"word " * count}</main></body></html>')


class IndexPolicy(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for path, count, other in (("", 5, ""), ("thanks/", 20, "fr/merci/"), ("fr/merci/", 400, "thanks/"), ("story/", 400, "")):
            (self.root / path).mkdir(parents=True, exist_ok=True)
            (self.root / path / "index.html").write_text(page(path, count, other), encoding="utf-8")

    def read(self, path: str) -> str:
        return (self.root / path / "index.html").read_text(encoding="utf-8")

    def test_a_thin_page_goes_with_its_translation(self) -> None:
        self.assertEqual(index_policy.apply(self.root), 2)
        for path in ("thanks/", "fr/merci/"):
            self.assertIn('content="noindex, follow"', self.read(path))
            self.assertNotIn("hreflang", self.read(path))

    def test_a_home_page_and_a_full_page_stay(self) -> None:
        index_policy.apply(self.root)
        for path in ("", "story/"):
            self.assertIn('content="index, follow"', self.read(path))

    def test_running_twice_changes_nothing(self) -> None:
        index_policy.apply(self.root)
        first = self.read("thanks/")
        self.assertEqual(index_policy.apply(self.root), 0)
        self.assertEqual(self.read("thanks/"), first)

    def test_the_readability_gate_still_reads_a_hidden_sample(self) -> None:
        index_policy.apply(self.root)
        self.assertFalse(readability_html.read(self.read("thanks/")).noindex)


class Facts(unittest.TestCase):
    def parse(self, body: str) -> Page:
        found = Page()
        found.feed(f"<html lang='en'><body>{body}</body></html>")
        return found

    def test_kinds(self) -> None:
        kinds = {"": 2, "fr/": 2, "themes/blog/": 2, "fr/themes/blog/": 2, "blog/": 1, "blog/fr/": 1, "blog/about/": 0}
        self.assertEqual({path: seo_facts.kind(path) for path in kinds}, kinds)

    def test_a_skipped_heading_level_counts(self) -> None:
        self.assertEqual(seo_facts.skips(self.parse("<h1>a</h1><h3>b</h3>")), 1)
        self.assertEqual(seo_facts.skips(self.parse("<h1>a</h1><h2>b</h2><h3>c</h3><h2>d</h2>")), 0)

    def test_weak_links_count(self) -> None:
        self.assertEqual(seo_facts.weak_links(self.parse('<a href="/x/">Read more</a><a href="http://x.test/">Site</a><a href="/x/index.html">Page</a><a href="/x/">Prices</a>')), 3)

    def test_broken_structured_data_counts(self) -> None:
        self.assertEqual(seo_facts.broken_data(self.parse('<script type="application/ld+json">{oops</script>')), 1)
        app = '{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "x"}'
        self.assertEqual(seo_facts.broken_data(self.parse(f'<script type="application/ld+json">{app}</script>')), 1)

    def test_the_same_text_gives_the_same_number(self) -> None:
        self.assertEqual(seo_facts.digest(" A title "), seo_facts.digest("a title"))
        self.assertNotEqual(seo_facts.digest("a title"), seo_facts.digest("another title"))


if __name__ == "__main__":
    unittest.main()
