# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the required-file rule in scripts/validate.py.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import validate

SKELETONIC = "_layouts/skeletonic.min.css"


def missing_skeletonic_errors(theme: str) -> list[str]:
    """check_theme errors about Skeletonic for a copy of `theme` without it."""
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "themes" / theme
        shutil.copytree(ROOT / "themes" / theme, copy)
        (copy / SKELETONIC).unlink()
        errors = validate.check_theme(Path(tmp), theme)
    return [e for e in errors if "skeletonic" in e]


class RequiredFiles(unittest.TestCase):
    def test_archetype_requires_skeletonic(self) -> None:
        self.assertIn(SKELETONIC, validate.required_files(site_theme=False))

    def test_site_theme_does_not(self) -> None:
        required = validate.required_files(site_theme=True)
        self.assertNotIn(SKELETONIC, required)
        self.assertIn("_layouts/styles.css", required)

    def test_archetype_without_core_fails(self) -> None:
        self.assertEqual(
            missing_skeletonic_errors("apex"), [f"apex: missing {SKELETONIC}"]
        )

    def test_site_theme_without_core_passes(self) -> None:
        self.assertEqual(missing_skeletonic_errors("entropy"), [])


if __name__ == "__main__":
    unittest.main()
