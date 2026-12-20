# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the anonymous-theme rule in scripts/validate.py.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import validate


def anonymous_errors(files: dict[str, str]) -> list[str]:
    """check_anonymous errors for a theme holding exactly `files`."""
    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / "cryptography"
        for rel, text in files.items():
            path = theme / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return validate.check_anonymous(theme, "cryptography")


class AnonymousThemeTest(unittest.TestCase):
    def test_brand_in_a_layout_fails(self) -> None:
        errors = anonymous_errors({"_layouts/footer.html": "<p>KyberLib on crates</p>"})
        self.assertEqual(len(errors), 1)
        self.assertIn("_layouts/footer.html", errors[0])
        self.assertIn("kyberlib", errors[0])

    def test_person_in_content_fails(self) -> None:
        errors = anonymous_errors({"content/fr/about.md": "Écrit par Sebastien Rousseau."})
        self.assertEqual(len(errors), 2)

    def test_gallery_and_generator_urls_pass(self) -> None:
        errors = anonymous_errors({
            "theme.toml": 'homepage = "https://github.com/sebastienrousseau/ssg-themes.github.io"',
            "_layouts/footer.html": '<a href="https://github.com/sebastienrousseau/static-site-generator">SSG</a>',
        })
        self.assertEqual(errors, [])

    def test_owner_url_beyond_the_allowed_ones_fails(self) -> None:
        errors = anonymous_errors({"README.md": "https://github.com/sebastienrousseau/kyberlib"})
        self.assertTrue(any("rousseau" in e for e in errors))

    def test_licence_notice_under_licenses_passes(self) -> None:
        errors = anonymous_errors({"LICENSES/UPSTREAM-MIT.txt": "Copyright (c) Sebastien Rousseau"})
        self.assertEqual(errors, [])

    def test_short_brand_word_fails(self) -> None:
        errors = anonymous_errors({"_layouts/footer.html": "<p>uon.me runs uon-exec</p>"})
        self.assertEqual(len(errors), 1)
        self.assertIn("'uon'", errors[0])

    def test_short_brand_inside_other_text_passes(self) -> None:
        errors = anonymous_errors({"assets/clock.svg": "data:image/png;base64,kDYHsUOnOj+2J"})
        self.assertEqual(errors, [])

    def test_every_anonymous_theme_is_registered(self) -> None:
        self.assertLessEqual(set(validate.ANONYMOUS_THEMES), set(validate.THEMES))


if __name__ == "__main__":
    unittest.main()


def credit_errors(theme_name: str, text: str) -> list[str]:
    """check_anonymous errors for one content page in theme `theme_name`."""
    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / theme_name
        page = theme / "content" / "colophon.md"
        page.parent.mkdir(parents=True)
        page.write_text(text, encoding="utf-8")
        return validate.check_anonymous(theme, theme_name)


class CreditExceptionTest(unittest.TestCase):
    CREDIT = (
        "Drawn by [Sine Wave Generator]"
        "(https://github.com/sebastienrousseau/sine-wave-generator)."
    )

    def test_audio_may_credit_its_wave_library(self) -> None:
        self.assertEqual(credit_errors("audio", self.CREDIT), [])

    def test_other_themes_may_not(self) -> None:
        errors = credit_errors("cli", self.CREDIT)
        self.assertTrue(any("sine wave generator" in e for e in errors), errors)
        self.assertTrue(any("rousseau" in e for e in errors), errors)

    def test_audio_still_may_not_name_the_owner(self) -> None:
        errors = credit_errors("audio", "Written by Sebastien Rousseau.")
        self.assertEqual(len(errors), 2)
