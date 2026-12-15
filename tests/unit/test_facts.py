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


if __name__ == "__main__":
    unittest.main()
