# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/lang_pairs.py: English and French, page for page.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lang_pairs

I18N = '[i18n]\ndefault_locale = "en"\nlocales = ["en", "fr"]\n'


def page(key: str, language: str = "en-GB") -> str:
    return f'---\ntitle: "x"\nlanguage: "{language}"\ntranslation_key: "{key}"\n---\nBody\n'


class LangPairs(unittest.TestCase):
    def theme(self, root: Path, pages: dict[str, str], config: str = I18N,
              layout: str = "<html></html>") -> Path:
        theme = root / "t"
        (theme / "_layouts").mkdir(parents=True)
        (theme / "_layouts" / "base.html").write_text(layout)
        (theme / "ssg.toml").write_text(config)
        for rel, text in pages.items():
            path = theme / "content" / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        return theme

    def errors(self, pages, **kw) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            self.theme(Path(tmp), pages, **kw)
            return lang_pairs.check(Path(tmp), ["t"], pending=frozenset())

    def test_matched_pair_passes(self) -> None:
        self.assertEqual(self.errors({
            "index.md": page("home"), "fr/index.md": page("home", "fr-FR"),
            "about.md": page("about"), "fr/a-propos.md": page("about", "fr-FR"),
        }), [])

    def test_english_page_without_french_fails(self) -> None:
        errors = self.errors({
            "index.md": page("home"), "fr/index.md": page("home", "fr-FR"),
            "404.md": page("404"),
        })
        self.assertEqual(len(errors), 1)
        self.assertIn("404", errors[0])
        self.assertIn("no French page", errors[0])

    def test_french_page_without_english_fails(self) -> None:
        errors = self.errors({
            "index.md": page("home"), "fr/index.md": page("home", "fr-FR"),
            "fr/merci.md": page("thanks", "fr-FR"),
        })
        self.assertTrue(any("no English page" in e for e in errors), errors)

    def test_page_without_key_fails(self) -> None:
        errors = self.errors({
            "index.md": page("home"), "fr/index.md": page("home", "fr-FR"),
            "fr/x.md": '---\ntitle: "x"\n---\n',
        })
        self.assertTrue(any("translation_key" in e for e in errors), errors)

    def test_third_language_directory_fails(self) -> None:
        errors = self.errors({
            "index.md": page("home"), "fr/index.md": page("home", "fr-FR"),
            "de/index.md": page("home", "de-DE"),
        })
        self.assertTrue(any("de" in e and "English and French only" in e for e in errors), errors)

    def test_third_language_in_front_matter_fails(self) -> None:
        errors = self.errors({
            "index.md": page("home", "es-ES"), "fr/index.md": page("home", "fr-FR"),
        })
        self.assertTrue(any("es-ES" in e for e in errors), errors)

    def test_locales_other_than_en_fr_fail(self) -> None:
        errors = self.errors(
            {"index.md": page("home"), "fr/index.md": page("home", "fr-FR")},
            config='[i18n]\ndefault_locale = "en"\nlocales = ["en", "fr", "de"]\n',
        )
        self.assertTrue(any("locales" in e for e in errors), errors)

    def test_missing_i18n_fails(self) -> None:
        errors = self.errors(
            {"index.md": page("home"), "fr/index.md": page("home", "fr-FR")}, config="",
        )
        self.assertTrue(any("[i18n]" in e for e in errors), errors)

    def test_third_language_hreflang_in_layout_fails(self) -> None:
        errors = self.errors(
            {"index.md": page("home"), "fr/index.md": page("home", "fr-FR")},
            layout='<link rel="alternate" hreflang="de-DE" href="/de/">',
        )
        self.assertTrue(any("hreflang" in e and "de-DE" in e for e in errors), errors)

    def test_pending_theme_is_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.theme(Path(tmp), {"index.md": page("home")})
            self.assertEqual(lang_pairs.check(Path(tmp), ["t"], pending=frozenset({"t"})), [])

    def test_pending_set_only_shrinks(self) -> None:
        # The set started with the eleven themes other streams were
        # translating; nothing may join it, it only empties as they merge.
        self.assertLessEqual(lang_pairs.LANG_PENDING, frozenset({
            "academic", "payments", "club", "opensource", "accounting", "data",
            "specification", "platform", "planner", "font", "security",
        }))


if __name__ == "__main__":
    unittest.main()
