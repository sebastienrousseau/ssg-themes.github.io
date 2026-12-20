# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the retired-theme rule in scripts/validate.py.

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

STUB = (
    '<link rel="canonical" href="https://example.com/{dest}/" />'
    '<meta name="robots" content="noindex, follow" />'
)


def write_stub(public: Path, path: str, dest: str) -> None:
    """A redirect stub at public/<path>/ pointing at /<dest>/."""
    page = public / path / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(STUB.format(dest=dest), encoding="utf-8")


def waveform_errors(extra: str | None = None, skip: str | None = None) -> list[str]:
    """check_retired_redirects errors about waveform for a built tree that
    holds its root stub and moved-page stubs, minus `skip`, plus a page at
    `extra`."""
    with tempfile.TemporaryDirectory() as tmp:
        public = Path(tmp) / "public"
        write_stub(public, "waveform", "audio")
        for old, new in validate.RETIRED_PAGES.items():
            if old != skip:
                write_stub(public, old, new)
        if extra:
            page = public / extra / "index.html"
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text("<html></html>", encoding="utf-8")
        errors = validate.check_retired_redirects(Path(tmp))
    return [e for e in errors if "waveform" in e]


class RetiredPages(unittest.TestCase):
    def test_moved_page_stubs_pass(self) -> None:
        self.assertEqual(waveform_errors(), [])

    def test_leftover_page_fails(self) -> None:
        self.assertEqual(
            waveform_errors(extra="waveform/leftover"),
            [
                (
                    "repo: waveform/leftover/index.html is a page of the retired "
                    "waveform theme; only its redirect stubs may stay"
                )
            ],
        )

    def test_missing_moved_page_stub_fails(self) -> None:
        self.assertEqual(
            waveform_errors(skip="waveform/api"),
            [
                "repo: retired path /waveform/api/ must redirect to /audio/documentation/"
            ],
        )


class RetiredPagesFile(unittest.TestCase):
    def test_comments_and_blank_lines_are_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pages.txt"
            path.write_text(
                "# a comment\n\nold/page new/page\nold/fr/page new\n#\n",
                encoding="utf-8",
            )
            self.assertEqual(
                validate.load_retired_pages(path),
                {"old/page": "new/page", "old/fr/page": "new"},
            )

    def test_french_flag_marks_french_roots(self) -> None:
        self.assertEqual(validate.RETIRED_PATHS["library"], "docs")
        self.assertIn("library", validate.RETIRED_WITH_FR)
        self.assertNotIn("manual", validate.RETIRED_WITH_FR)

    def test_every_retired_page_belongs_to_a_retired_slug(self) -> None:
        slugs = {old.split("/", 1)[0] for old in validate.RETIRED_PAGES}
        self.assertEqual(slugs - set(validate.RETIRED_PATHS), set())


if __name__ == "__main__":
    unittest.main()
