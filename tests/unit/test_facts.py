# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/facts.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import facts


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


class ConfirmedBySource(unittest.TestCase):
    def test_a_report_counts_only_for_the_image_it_names(self) -> None:
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text('<img src="a.webp" alt=""><img src="b.webp">', encoding="utf-8")
            report = root / "accessibility-report.json"
            report.write_text(json.dumps({"pages": [{"path": "index.html", "issues": [
                {"criterion": "1.1.1", "message": "<img> missing alt text: a.webp"}]}]}), encoding="utf-8")
            self.assertEqual(facts.confirmed_issues(report), 0)


class FrenchFacts(unittest.TestCase):
    def test_french_figures_use_a_decimal_comma_and_ko(self) -> None:
        self.assertEqual(facts.french({"heaviest": "12.4 KB", "a11y": "0"}),
                         {"heaviest": "12,4\u00a0Ko", "a11y": "0"})

    def test_fill_and_unfilled(self) -> None:
        html = '<b data-fact="a11y">—</b><b data-fact="tokens">—</b>'
        filled = facts.fill_facts(html, {"a11y": "0"})
        self.assertIn('<b data-fact="a11y">0</b>', filled)
        self.assertEqual(facts.unfilled(filled), ["tokens"])


if __name__ == "__main__":
    unittest.main()
