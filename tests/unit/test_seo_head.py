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

    def test_noindex_page_drops_hreflang_and_canonicalises_internal_index_links(self) -> None:
        sample = HEAD.replace("</head>", '</head><body><a href="/research/about/index.html">About</a></body>')
        out = seo_head.fix_page(sample, home=False, force_noindex=True)
        self.assertIn('content="noindex, follow"', out)
        self.assertNotIn("hreflang=", out)
        self.assertIn('href="/research/about/"', out)

    def test_promotes_post_lead_and_author_card_asides_for_reader_view(self) -> None:
        sample = HEAD.replace(
            "</head>",
            '</head><body><article class="report-article">'
            '<aside class="post-lead"><p class="post-lead-tldr">TL;DR.</p></aside>'
            '<aside class="author-card" aria-label="À propos"><span>Nora</span></aside>'
            "</article></body>",
        )
        out = seo_head.fix_page(sample, home=False)
        self.assertIn('<section class="post-lead" aria-label="Article summary">', out)
        self.assertIn('<section class="author-card" aria-label="À propos">', out)
        self.assertNotIn("<aside", out)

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

    def test_removes_empty_loc_news_sitemap_and_cleans_mixed_entries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "news-sitemap.xml").write_text(
                '<urlset><url><loc></loc><news:news></news:news></url></urlset>',
                encoding="utf-8",
            )
            self.assertEqual(seo_head.prune(root), 1)
            self.assertFalse((root / "news-sitemap.xml").exists())

            (root / "news-sitemap.xml").write_text(
                "<urlset>"
                "<url><loc></loc><news:news></news:news></url>"
                f"<url><loc>{O}/post/</loc></url>"
                "</urlset>",
                encoding="utf-8",
            )
            self.assertEqual(seo_head.prune(root), 0)
            cleaned = (root / "news-sitemap.xml").read_text(encoding="utf-8")
            self.assertNotIn("<loc></loc>", cleaned)
            self.assertIn(f"<loc>{O}/post/</loc>", cleaned)


class MissingAlternates(unittest.TestCase):
    def site(self, tmp: str, robots: str = "") -> tuple[Path, Path]:
        root, content = Path(tmp) / "research", Path(tmp) / "content"
        (content / "fr").mkdir(parents=True)
        for md, folder in (("papers.md", "papers"), ("fr/articles.md", "fr/articles")):
            (content / md).write_text('---\ntranslation_key: "papers"\n---\nText\n', encoding="utf-8")
            page = root / folder / "index.html"
            page.parent.mkdir(parents=True)
            page.write_text(f'<head>{robots}<link rel="canonical" href="{O}/{folder}/"></head>'
                            '<a class="ap-lang-item" href="/research/" data-lang="en" lang="en">English</a>'
                            '<a class="ap-lang-item" href="/research/fr/" data-lang="fr" lang="fr">Français</a>', encoding="utf-8")
        return root, content

    def test_each_edition_names_both_and_the_menu_follows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, content = self.site(tmp)
            self.assertEqual(seo_head.add_missing_alternates(root, content), 2)
            for folder in ("papers", "fr/articles"):
                text = (root / folder / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'hreflang="en-GB" href="{O}/papers/"', text)
                self.assertIn(f'hreflang="fr" href="{O}/fr/articles/"', text)
                self.assertIn(f'hreflang="x-default" href="{O}/papers/"', text)
                self.assertIn('href="/research/papers/" data-lang="en"', text)
                self.assertIn('href="/research/fr/articles/" data-lang="fr"', text)
            self.assertEqual(seo_head.add_missing_alternates(root, content), 0, "a second run changes nothing")

    def test_a_noindex_page_gets_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, content = self.site(tmp, '<meta name="robots" content="noindex, follow">')
            self.assertEqual(seo_head.add_missing_alternates(root, content), 0)


if __name__ == "__main__":
    unittest.main()
