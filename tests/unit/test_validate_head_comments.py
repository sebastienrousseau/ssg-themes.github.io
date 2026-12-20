# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the head-comment quote rule in scripts/validate.py.

ssg 0.0.77's SRI pillar misreads a page whose <head> holds a comment with
an unpaired apostrophe and reports "SRI mismatch" for a correct hash.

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


def head_comment_errors(layout: str, partials: dict[str, str] | None = None) -> list[str]:
    """check_head_comments errors for a theme whose base layout is `layout`."""
    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / "accounting"
        (theme / "_layouts" / "partials").mkdir(parents=True)
        (theme / "_layouts" / "base.html").write_text(layout, encoding="utf-8")
        for name, text in (partials or {}).items():
            (theme / "_layouts" / "partials" / f"{name}.html").write_text(text, encoding="utf-8")
        return validate.check_head_comments(theme, "accounting")


def page(head_comment: str, body_comment: str = "") -> str:
    return (
        f'<html><head><!-- {head_comment} -->'
        '<script src="/theme-init.js"></script></head>'
        f"<body><!-- {body_comment} --><p>It's fine here.</p></body></html>"
    )


class HeadComments(unittest.TestCase):
    def test_apostrophe_in_head_comment_fails(self) -> None:
        errors = head_comment_errors(page("the theme's component extensions"))
        self.assertEqual(len(errors), 1)
        self.assertIn("accounting", errors[0])
        self.assertIn("base.html:1", errors[0])

    def test_double_quote_in_head_comment_fails(self) -> None:
        self.assertEqual(len(head_comment_errors(page('see README "Security"'))), 1)

    def test_plain_head_comment_passes(self) -> None:
        self.assertEqual(head_comment_errors(page("the theme component extensions")), [])

    def test_quotes_outside_head_comments_pass(self) -> None:
        # Attribute values and body comments are not what the SRI pillar trips on.
        self.assertEqual(head_comment_errors(page("plain", "the body's note")), [])

    def test_quote_in_partial_included_in_head_fails(self) -> None:
        layout = "<html><head>{{> csp}}</head><body>{{> footer}}</body></html>"
        partials = {"csp": "<!-- the site's policy --><meta />", "footer": "<!-- it's fine -->"}
        errors = head_comment_errors(layout, partials)
        self.assertEqual(len(errors), 1)
        self.assertIn("partials/csp.html", errors[0])


if __name__ == "__main__":
    unittest.main()
