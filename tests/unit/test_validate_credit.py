# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the footer-credit rule in scripts/validate.py.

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

LINK = (
    '<p class="footer-credit"><a class="made-with-ssg" '
    'href="{{site_path}}{{#if slug_made_with}}{{slug_made_with}}{{else}}'
    'made-with-static-site-generator/{{/if}}">{{#if label_made_with}}'
    "{{label_made_with}}{{else}}Made with Static Site Generator{{/if}}</a></p>"
)
PAGE = "content/made-with-static-site-generator.md"
PAGE_FR = "content/fr/fait-avec-static-site-generator.md"


def credit_errors(files: dict[str, str]) -> list[str]:
    """check_footer_credit errors for a theme holding exactly `files`."""
    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / "blog"
        for rel, text in files.items():
            path = theme / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return validate.check_footer_credit(theme, "blog")


class FooterCreditTest(unittest.TestCase):
    def test_link_and_pages_pass(self) -> None:
        errors = credit_errors({
            "_layouts/footer.html": LINK,
            PAGE: "---\n---\n",
            "content/fr/index.md": "---\n---\n",
            PAGE_FR: "---\n---\n",
        })
        self.assertEqual(errors, [])

    def test_plain_link_passes(self) -> None:
        errors = credit_errors({
            "_layouts/footer.html": (
                '<a class="made-with-ssg" href="{{site_path}}'
                'made-with-static-site-generator/">Made with Static Site Generator</a>'
            ),
            PAGE: "",
        })
        self.assertEqual(errors, [])

    def test_missing_link_fails(self) -> None:
        errors = credit_errors({"_layouts/footer.html": "<p>©</p>", PAGE: ""})
        self.assertEqual(len(errors), 1)
        self.assertIn("exactly one made-with-ssg link", errors[0])

    def test_retired_external_credit_fails(self) -> None:
        errors = credit_errors({
            "_layouts/footer.html": validate.SHOWCASE_CREDIT_MARKUP,
            PAGE: "",
        })
        self.assertEqual(len(errors), 3)
        self.assertTrue(any("own made-with-static-site-generator/" in e for e in errors))
        self.assertTrue(any("must read" in e for e in errors))
        self.assertTrue(any("retired London credit" in e for e in errors))

    def test_missing_page_fails(self) -> None:
        errors = credit_errors({"_layouts/footer.html": LINK})
        self.assertEqual(errors, [f"blog: missing {PAGE}, the page the footer credit links to"])

    def test_missing_french_page_fails(self) -> None:
        errors = credit_errors({
            "_layouts/footer.html": LINK,
            PAGE: "",
            "content/fr/index.md": "",
        })
        self.assertEqual(
            errors, [f"blog: missing {PAGE_FR}, the page the footer credit links to"]
        )

    def test_two_links_fail(self) -> None:
        errors = credit_errors({"_layouts/footer.html": LINK + LINK, PAGE: ""})
        self.assertEqual(len(errors), 1)
        self.assertIn("found 2", errors[0])

    def test_every_theme_is_checked_unless_pending(self) -> None:
        on_disk = {p.parent.name for p in (ROOT / "themes").glob("*/theme.toml")}
        self.assertLessEqual(validate.PENDING_CREDIT, on_disk)
        for name in sorted(on_disk - validate.PENDING_CREDIT):
            with self.subTest(theme=name):
                self.assertEqual(validate.check_footer_credit(ROOT / "themes" / name, name), [])


if __name__ == "__main__":
    unittest.main()
