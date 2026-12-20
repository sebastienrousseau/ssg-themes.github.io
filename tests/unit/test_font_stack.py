# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the one-type-family rule (scripts/font_stack.py).

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import font_stack
import validate

SYSTEM = font_stack.SYSTEM_STACK
MONO = font_stack.MONO_STACK
CORE = (
    ':root{--font:"Open Sans", sans-serif;--font-system:-apple-system, '
    'system-ui, "SF Pro Text", "Segoe UI", roboto,\n    "Helvetica Neue", '
    "arial, sans-serif;}body{font-family:var(--font-system)}"
    "html{font-family:sans-serif}"
)


def font_errors(files: dict[str, str | bytes], name: str = "blog",
                pending: frozenset[str] = frozenset()) -> list[str]:
    """font_stack.check errors for one theme holding exactly `files`."""
    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / name
        for rel, body in {"_layouts/skeletonic.min.css": CORE, **files}.items():
            path = theme / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(body, bytes):
                path.write_bytes(body)
            else:
                path.write_text(body, encoding="utf-8")
        return font_stack.check(Path(tmp), [name], pending)


def css(body: str) -> dict[str, str]:
    return {"_layouts/styles.css": body}


class StacksPass(unittest.TestCase):
    def test_literal_stacks_pass(self) -> None:
        self.assertEqual(font_errors(css(
            f"body {{ font-family: {SYSTEM}; }}\ncode {{ font-family: {MONO}; }}"
        )), [])

    def test_tokens_resolving_to_stacks_pass(self) -> None:
        self.assertEqual(font_errors(css(
            f":root {{ --font-sans: {SYSTEM}; --font-mono: {MONO};"
            " --topbar-font: var(--font-mono); }\n"
            "h1 { font-family: var(--font-sans); }\n"
            "nav { font-family: var(--topbar-font, inherit) !important; }\n"
            "kbd { font: 600 var(--step--1)/1.2 var(--font-mono); }"
        )), [])

    def test_core_token_and_keywords_pass(self) -> None:
        self.assertEqual(font_errors(css(
            "p { font-family: var(--font-system); }\n"
            "button { font: inherit; }\nb { font-family: inherit; }\n"
            "pre { font-family: monospace; }\n"
            "/* font: a comment that reads like a shorthand, Inter */"
        )), [])

    def test_theme_definition_overrides_core(self) -> None:
        self.assertEqual(font_errors(css(
            f":root {{ --font: {SYSTEM}; }} p {{ font-family: var(--font); }}"
        )), [])


class OtherFamiliesFail(unittest.TestCase):
    def assertFails(self, files: dict, needle: str) -> None:
        errors = font_errors(files)
        self.assertTrue(errors, "expected a failure")
        self.assertTrue(any(needle in e for e in errors), errors)

    def test_named_face_fails(self) -> None:
        self.assertFails(css('h1 { font-family: "Inter", sans-serif; }'), "Inter")

    def test_serif_keyword_fails(self) -> None:
        self.assertFails(css("h1 { font-family: Georgia, serif; }"), "serif")

    def test_token_with_other_face_fails(self) -> None:
        self.assertFails(css(
            ':root { --font-serif: "Newsreader", Georgia, serif; }'
            " h2 { font-family: var(--font-serif); }"
        ), "var(--font-serif)")

    def test_core_open_sans_token_fails(self) -> None:
        self.assertFails(css("p { font-family: var(--font); }"), "var(--font)")

    def test_shorthand_with_other_face_fails(self) -> None:
        self.assertFails(css(
            "h3 { font: 600 1.25rem/1.2 'Iowan Old Style', serif; }"
        ), "font shorthand")

    def test_near_miss_stack_fails(self) -> None:
        self.assertFails(css(
            'p { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }'
        ), "BlinkMacSystemFont")

    def test_font_face_fails(self) -> None:
        self.assertFails(css(
            '@font-face { font-family: "X"; src: url(x.woff2); }'
        ), "@font-face")

    def test_font_file_fails(self) -> None:
        self.assertFails({"assets/_root/fonts/x.woff2": b"wOF2"}, "ships font file")

    def test_layout_style_attribute_fails(self) -> None:
        self.assertFails({
            "_layouts/base.html": '<p style="font-family: \'Inter\'">x</p>'
        }, "base.html")

    def test_svg_attribute_fails(self) -> None:
        self.assertFails({
            "assets/card.svg": '<svg><text font-family="Georgia,serif">x</text></svg>'
        }, "card.svg")


class PendingThemes(unittest.TestCase):
    BAD = css('h1 { font-family: "Inter", sans-serif; }')

    def test_listed_theme_is_exempt(self) -> None:
        self.assertEqual(
            font_errors(self.BAD, "research", frozenset({"research"})), []
        )

    def test_unlisted_theme_is_not_exempt(self) -> None:
        self.assertTrue(font_errors(self.BAD, "blog", frozenset({"research"})))

    def test_default_list_names_only_real_themes(self) -> None:
        self.assertLessEqual(font_stack.FONT_PENDING, frozenset(validate.THEMES))
        self.assertLessEqual(len(font_stack.FONT_PENDING), 8)

    def test_default_list_does_not_exempt_others(self) -> None:
        others = sorted(set(validate.THEMES) - font_stack.FONT_PENDING)
        self.assertTrue(others)
        for name in others[:3]:
            self.assertTrue(
                font_errors(self.BAD, name, font_stack.FONT_PENDING), name
            )


if __name__ == "__main__":
    unittest.main()
