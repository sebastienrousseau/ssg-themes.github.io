# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/schema_types.py."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import schema_types

OFFER = {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}


class SchemaTypes(unittest.TestCase):
    def test_an_app_with_no_rating_or_review_is_a_fault(self) -> None:
        app = {"@type": "SoftwareApplication", "name": "x", "offers": OFFER}
        self.assertEqual(schema_types.faults(app), ["SoftwareApplication needs aggregateRating or review"])
        self.assertEqual(schema_types.faults({**app, "review": [{"@id": "#r"}]}), [])

    def test_a_field_on_the_wrong_type_is_a_fault(self) -> None:
        self.assertEqual(schema_types.faults({"@type": "SoftwareSourceCode", "name": "x", "logo": "y"}), ["SoftwareSourceCode has no field logo"])
        self.assertIn("SoftwareApplication has no field codeRepository", schema_types.faults({"@type": "SoftwareApplication", "codeRepository": "x"}))

    def test_an_unknown_type_is_a_fault(self) -> None:
        self.assertEqual(schema_types.faults({"@type": "Widget"}), ["Widget is not in schema_fields.json"])

    def test_nested_and_listed_entities_are_read(self) -> None:
        data = {"@context": "https://schema.org", "@graph": [{"@type": ["WebPage", "FAQPage"], "about": {"@type": "Product", "name": "x"}}]}
        self.assertEqual(schema_types.faults(data), ["FAQPage needs mainEntity", "FAQPage has no field about", "Product needs offers or aggregateRating or review"])

    def test_a_theme_as_a_creative_work_passes(self) -> None:
        self.assertEqual(schema_types.faults({"@type": "CreativeWork", "name": "x", "version": "0.0.1", "offers": OFFER, "encoding": {"@type": "MediaObject", "contentUrl": "x"}}), [])


if __name__ == "__main__":
    unittest.main()
