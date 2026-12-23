# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Invariants for the Academic site-tier profile theme."""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import validate

ACADEMIC = ROOT / "themes" / "academic"
SECTION_OPEN_RE = re.compile(r"<section\b[^>]*>", re.IGNORECASE)
PRIMARY_PILL_RE = re.compile(r'<a\s+class="pill"\s+href="([^"]*)"', re.IGNORECASE)


class AcademicThemeInvariantsTest(unittest.TestCase):
    def test_home_caps_sections_at_seven_in_english_and_french(self) -> None:
        index_layout = (ACADEMIC / "_layouts" / "index.html").read_text(encoding="utf-8")
        for rel in ("content/index.md", "content/fr/index.md"):
            body = (ACADEMIC / rel).read_text(encoding="utf-8").split("---", 2)[2]
            rendered = index_layout.replace("{{!content}}", body)
            match = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", rendered, re.IGNORECASE)
            self.assertIsNotNone(match, rel)
            sections = SECTION_OPEN_RE.findall(match.group(1))
            self.assertLessEqual(
                len(sections),
                7,
                f"{rel}: expected <= 7 <section> elements in <main>, got {len(sections)}",
            )

    def test_hero_and_finale_use_contact_as_primary_cta(self) -> None:
        for name in ("base.html", "index.html"):
            layout = (ACADEMIC / "_layouts" / name).read_text(encoding="utf-8")
            hero = re.search(r'<section class="home-intro[\s\S]*?</section>', layout)
            finale = re.search(r'<aside class="feat dark feat-finale[\s\S]*?</aside>', layout)
            self.assertIsNotNone(hero, name)
            self.assertIsNotNone(finale, name)
            hero_pills = PRIMARY_PILL_RE.findall(hero.group(0))
            finale_pills = PRIMARY_PILL_RE.findall(finale.group(0))
            self.assertEqual(len(hero_pills), 1, name)
            self.assertIn("contact_url", hero_pills[0], name)
            self.assertEqual(len(finale_pills), 1, name)
            self.assertIn("contact_url", finale_pills[0], name)

    def test_academic_has_no_inline_executable_js_or_em_dashes(self) -> None:
        for path in sorted(ACADEMIC.rglob("*")):
            if not path.is_file() or any(
                part in {".ssg", ".ssg-cache", ".meta"} for part in path.parts
            ):
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            rel = path.relative_to(ACADEMIC)
            self.assertNotIn("\u2014", text, f"{rel} contains U+2014")
            self.assertNotIn("\u2015", text, f"{rel} contains U+2015")
            if path.suffix in {".html", ".md"}:
                for match in re.finditer(r"<script\b([^>]*)>", text, re.IGNORECASE):
                    attrs = match.group(1)
                    if (
                        "src=" not in attrs
                        and "ld+json" not in attrs
                        and "speculationrules" not in attrs
                    ):
                        self.fail(f"{rel} contains inline executable script: {attrs}")

    def test_validate_ignores_ds_store_only_retired_theme_dirs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            themes_dir = fake_root / "themes"
            for slug in validate.THEMES:
                (themes_dir / slug).mkdir(parents=True)
                (themes_dir / slug / "theme.toml").write_text('name = "x"\n', encoding="utf-8")
            (themes_dir / "retired-ghost" / "assets").mkdir(parents=True)
            (themes_dir / "retired-ghost" / ".DS_Store").write_bytes(b"\x00")
            (themes_dir / "retired-ghost" / "assets" / ".DS_Store").write_bytes(b"\x00")
            (fake_root / "showcase" / "content").mkdir(parents=True)
            cards = "".join(
                f'<h3>{slug.capitalize()}</h3><a href="{slug}/">demo</a>'
                for slug in validate.THEMES
            )
            (fake_root / "showcase" / "content" / "index.md").write_text(
                f"30 themes\n{cards}",
                encoding="utf-8",
            )
            (fake_root / "README.md").write_text(
                "\n".join(f"themes/{slug}/" for slug in validate.THEMES),
                encoding="utf-8",
            )
            errs = validate.check_registration(fake_root)
            self.assertFalse(
                any("retired-ghost" in err for err in errs),
                f"unexpected retired-ghost failure: {errs}",
            )

    def test_hero_headings_precede_hero_images_in_dom(self) -> None:
        checks = (
            ROOT / "themes" / "academic" / "_layouts" / "story.html",
            ROOT / "themes" / "consulting" / "_layouts" / "index.html",
            ROOT / "themes" / "ecommerce" / "_layouts" / "product.html",
        )
        for path in checks:
            html = path.read_text(encoding="utf-8")
            h1_idx = html.index("<h1")
            img_idx = html.index("<img")
            self.assertLess(
                h1_idx,
                img_idx,
                f"{path.relative_to(ROOT)}: <h1> must precede lead <img> in DOM order",
            )

    def test_sample_articles_are_self_contained_for_reader_view(self) -> None:
        sample_articles = sorted((ACADEMIC / "content").glob("2026-*.md")) + sorted(
            (ACADEMIC / "content" / "fr").glob("2026-*.md")
        )
        self.assertEqual(len(sample_articles), 6)
        for path in sample_articles:
            body = path.read_text(encoding="utf-8").split("---", 2)[2]
            rel = path.relative_to(ROOT)
            for interruption in ("article-cta", "related-posts", "cluster-links", "post-lead-related"):
                self.assertNotIn(
                    interruption,
                    body,
                    f"{rel}: {interruption} must live outside <article class='report-article'>",
                )
            self.assertIn('class="author-card"', body, f"{rel}: author bio must close article flow")
            plain = re.sub(r"<[^>]+>", " ", body)
            words = re.findall(r"[\w'-]+", plain)
            self.assertGreaterEqual(
                len(words),
                280,
                f"{rel}: expected >= 280 narrative words for Reader View, got {len(words)}",
            )

    def test_content_avoids_spatial_layout_references(self) -> None:
        spatial = re.compile(
            r"\b(timeline on the right|in the sidebar|chart on the right|chronologie ci-contre)\b",
            re.IGNORECASE,
        )
        for md in sorted((ROOT / "themes").rglob("*.md")):
            text = md.read_text(encoding="utf-8")
            self.assertIsNone(
                spatial.search(text),
                f"{md.relative_to(ROOT)} contains spatial layout phrase",
            )


if __name__ == "__main__":
    unittest.main()
