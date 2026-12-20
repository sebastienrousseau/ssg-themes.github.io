# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the shared-FAQ rule in scripts/validate.py.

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

TEMPLATE = validate.FAQ_BLOCK_FILE.read_text(encoding="utf-8")
ITEM = (
    '<details class="faq-item"><summary>Q?</summary>'
    '<div class="faq-answer"><p>A.</p></div></details>'
)
SECTION = (
    '<section class="faq" aria-labelledby="faq-heading">'
    '<h2 id="faq-heading" class="faq-title">Questions</h2>'
    f'<div class="faq-list">{ITEM}</div></section>'
)
CSS = TEMPLATE.replace("var(--ink);", "var(--fg);", 1)


def faq_errors(files: dict[str, str], name: str = "blog") -> list[str]:
    """check_faq errors for a theme holding exactly `files`."""
    with tempfile.TemporaryDirectory() as tmp:
        theme = Path(tmp) / name
        for rel, text in files.items():
            path = theme / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return validate.check_faq(theme, name, TEMPLATE)


class FaqTest(unittest.TestCase):
    def test_contract_and_block_pass(self) -> None:
        errors = faq_errors({
            "content/index.md": f"---\n---\n{SECTION}\n",
            "_layouts/styles.css": f"body {{}}\n{CSS}",
        })
        self.assertEqual(errors, [])

    def test_escaped_front_matter_passes(self) -> None:
        escaped = SECTION.replace('"', '\\"')
        errors = faq_errors({
            "content/index.md": f'---\nbody: "{escaped}"\n---\n',
            "_layouts/styles.css": CSS,
        })
        self.assertEqual(errors, [])

    def test_missing_section_fails(self) -> None:
        errors = faq_errors({"content/index.md": "---\n---\n", "_layouts/styles.css": CSS})
        self.assertIn('blog: no <section class="faq"> (the shared FAQ)', errors)

    def test_pending_theme_may_lack_section(self) -> None:
        errors = faq_errors({"content/index.md": "---\n---\n"}, name="docs")
        self.assertEqual(errors, [])

    def test_bare_details_fails(self) -> None:
        section = SECTION.replace(ITEM, "<details><summary>Q?</summary><p>A.</p></details>")
        errors = faq_errors({"content/index.md": section, "_layouts/styles.css": CSS})
        self.assertTrue(any('must be class="faq-item"' in e for e in errors))

    def test_answer_wrapper_required(self) -> None:
        section = SECTION.replace('<div class="faq-answer"><p>A.</p></div>', "<p>A.</p>")
        errors = faq_errors({"content/index.md": section, "_layouts/styles.css": CSS})
        self.assertTrue(any("then a .faq-answer" in e for e in errors))

    def test_label_required(self) -> None:
        section = SECTION.replace(' aria-labelledby="faq-heading"', "")
        errors = faq_errors({"content/index.md": section, "_layouts/styles.css": CSS})
        self.assertTrue(any("aria-labelledby" in e for e in errors))

    def test_edited_block_fails(self) -> None:
        css = CSS.replace("transition: transform 0.25s ease;", "transition: none;")
        errors = faq_errors({"content/index.md": SECTION, "_layouts/styles.css": css})
        self.assertTrue(any("scripts/faq-block.css" in e for e in errors))

    def test_missing_block_fails(self) -> None:
        errors = faq_errors({"content/index.md": SECTION, "_layouts/styles.css": "body {}"})
        self.assertTrue(any("scripts/faq-block.css" in e for e in errors))

    def test_duplicate_block_fails(self) -> None:
        errors = faq_errors({"content/index.md": SECTION, "_layouts/styles.css": CSS + CSS})
        self.assertTrue(any("exactly once" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
