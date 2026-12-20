# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/facts.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import facts


class StampFilterCounts(unittest.TestCase):
    def test_stamps_live_counts_onto_filter_chips_idempotently(self) -> None:
        sample = (
            '<div class="tile-wrapper tile-hero"><p class="eyebrow">Hero</p></div>'
            '<div class="sc-filter-bar">'
            '<button type="button" class="sc-filter-chip" data-filter="all" aria-pressed="true">All</button>'
            '<button type="button" class="sc-filter-chip" data-filter="Documentation" aria-pressed="false">Documentation</button>'
            '<button type="button" class="sc-filter-chip" data-filter="Blog" aria-pressed="false">Blog</button>'
            "</div>"
            '<article class="tile-wrapper" data-tile-id="a"><p class="eyebrow">Documentation</p></article>'
            '<article class="tile-wrapper" data-tile-id="b"><p class="eyebrow">Documentation</p></article>'
        )
        stamped = facts.stamp_filter_counts(sample)
        self.assertIn(">All (2)</button>", stamped)
        self.assertIn(">Documentation (2)</button>", stamped)
        self.assertIn(">Blog (0)</button>", stamped)
        self.assertEqual(facts.stamp_filter_counts(stamped), stamped)


class ConfirmedA11yIssues(unittest.TestCase):
    """The generator flags decorative images (alt="") as missing alt text."""

    def _site(self, tmp: str, html: str, issues: list[dict]) -> Path:
        import json
        root = Path(tmp) / "theme"
        root.mkdir()
        (root / "index.html").write_text(html, encoding="utf-8")
        report = root / "accessibility-report.json"
        report.write_text(json.dumps({"total_issues": len(issues), "pages": [
            {"path": "index.html", "issues": issues}]}), encoding="utf-8")
        return report

    def test_decorative_images_are_not_issues(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            report = self._site(tmp, '<img src="a.webp" alt="">', [
                {"criterion": "1.1.1", "message": "<img> missing alt text: a.webp"}])
            self.assertEqual(facts.confirmed_issues(report), 0)

    def test_an_image_without_alt_still_counts(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            report = self._site(tmp, '<img src="a.webp"><img src="b.webp" alt="">', [
                {"criterion": "1.1.1", "message": "<img> missing alt text: a.webp"},
                {"criterion": "1.1.1", "message": "<img> missing alt text: b.webp"}])
            self.assertEqual(facts.confirmed_issues(report), 1)

    def test_other_criteria_count_as_reported(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            report = self._site(tmp, "<p>x</p>", [
                {"criterion": "2.4.4", "message": "link text"}])
            self.assertEqual(facts.confirmed_issues(report), 1)


if __name__ == "__main__":
    unittest.main()
