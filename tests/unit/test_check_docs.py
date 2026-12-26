# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/check_docs.py."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import check_docs

GOOD = "\n".join(f"## {name}\n" for name in check_docs.SECTIONS)


class Documents(unittest.TestCase):
    def test_sections_must_match_in_order(self) -> None:
        self.assertEqual(check_docs.readme_errors(GOOD), [])
        self.assertEqual(len(check_docs.readme_errors(GOOD.replace("## Install\n", ""))), 1)
        self.assertEqual(len(check_docs.readme_errors(GOOD + "## Extra\n")), 1)

    def test_an_unfilled_token_fails(self) -> None:
        self.assertEqual(check_docs.readme_errors(GOOD + "{{" + "LOGO_URL}}"), ["README.md: unfilled {{" + "LOGO_URL}}"])

    def test_a_dead_link_and_an_em_dash_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "A.md").write_text("[b](B.md) [web](https://x.org) \u2014 end", encoding="utf-8")
            self.assertEqual(len(check_docs.document_errors(root, "A.md")), 2)
            (root / "B.md").write_text("ok", encoding="utf-8")
            self.assertEqual(len(check_docs.document_errors(root, "A.md")), 1)
            self.assertEqual(check_docs.document_errors(root, "C.md"), ["C.md is missing"])


if __name__ == "__main__":
    unittest.main()
