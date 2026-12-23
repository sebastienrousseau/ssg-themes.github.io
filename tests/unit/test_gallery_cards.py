# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/gallery_cards.py: the gallery says what each theme is.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import gallery_cards as gc

MANIFEST = {
    "name": "research",
    "title": "Research",
    "category": "Developer Tools",
    "description": "Long description.",
    "use_case": "Research and essay publication",
    "use_case_fr": "Publication de recherche et d’essais",
    "catalogue_description": "Essay theme: a reading column.",
    "catalogue_description_fr": "Thème d’essais : une colonne de lecture.",
}


def card(slug, eyebrow, name, subhead, callout, demo="View demo", sep=":",
         alt="Preview of the {n} theme home page."):
    return (
        f'    <article class="tile-wrapper" data-tile-id="{slug}">\n'
        f'          <p class="eyebrow">{eyebrow}</p>\n'
        f"          <h3>{name}</h3>\n"
        f'          <p class="tile-subhead">{subhead}</p>\n'
        f'          <p class="tile-callout">{callout}</p>\n'
        f'          <a class="button" href="{slug}/" aria-label="{demo}{sep} {name}">{demo}</a>\n'
        f'          <img src="x" alt="{alt.format(n=name)}" />\n'
        "    </article>\n"
    )


EN_OK = card("research", "Developer Tools", "Research", "Essay theme: a reading column.",
             "3 layouts · Research and essay publication")
FR_OK = card("research", "Outils pour développeurs", "Research", "Thème d’essais : une colonne de lecture.",
             "3 gabarits · Publication de recherche et d’essais", demo="Voir la démo", sep="&nbsp;:",
             alt="Aperçu de la page d’accueil du thème {n}.")
README_OK = "| [Research](themes/research/) | Developer Tools | Essay theme: a reading column. |\n"
LLMS_OK = (
    "# SSG Themes\n\n> One production theme for Static Site Generator.\n\n## Themes\n\n"
    "- [Research](https://themes.static-site-generator.com/research/): Essay theme: a reading column.\n"
    "\n## Verified properties\n"
)
TOML_OK = 'name = "Research"\ndescription = "Long description."\n'


class Cards(unittest.TestCase):
    def repo(self, root: Path, manifest=None, en=EN_OK, fr=FR_OK, readme=README_OK,
             llms=LLMS_OK, toml=TOML_OK) -> Path:
        theme = root / "themes" / "research"
        (theme / "_layouts").mkdir(parents=True)
        for layout in ("base", "header", "footer", "index", "page", "404"):
            (theme / "_layouts" / f"{layout}.html").write_text("x")
        (theme / "theme.json").write_text(json.dumps(manifest or MANIFEST, ensure_ascii=False))
        (theme / "theme.toml").write_text(toml)
        (root / "showcase" / "content" / "fr").mkdir(parents=True)
        (root / "showcase" / "content" / "index.md").write_text(en)
        (root / "showcase" / "content" / "fr" / "index.md").write_text(fr)
        (root / "README.md").write_text(readme)
        (root / "llms.txt").write_text(llms)
        return root

    def errors(self, **kw) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            return gc.check(self.repo(Path(tmp), **kw))

    def test_matching_cards_pass(self) -> None:
        self.assertEqual(self.errors(), [])

    def test_layouts_count_page_templates_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self.repo(Path(tmp))
            self.assertEqual(gc.layout_count(root / "themes" / "research"), 3)

    def test_name_must_be_the_brand(self) -> None:
        errors = self.errors(en=EN_OK.replace("<h3>Research</h3>", "<h3>Essays</h3>"))
        self.assertTrue(any("name" in e and "Research" in e for e in errors), errors)

    def test_brand_must_be_the_slug(self) -> None:
        errors = self.errors(manifest={**MANIFEST, "title": "Essays"})
        self.assertTrue(any("slug" in e for e in errors), errors)

    def test_subhead_must_be_the_catalogue_description(self) -> None:
        errors = self.errors(en=EN_OK.replace("a reading column", "a serif column"))
        self.assertTrue(any("subhead" in e and "catalogue_description" in e for e in errors), errors)

    def test_french_subhead_must_be_the_french_description(self) -> None:
        errors = self.errors(fr=FR_OK.replace("une colonne", "un colonne"))
        self.assertTrue(any("fr/index.md" in e and "catalogue_description_fr" in e for e in errors), errors)

    def test_french_description_is_required(self) -> None:
        manifest = {k: v for k, v in MANIFEST.items() if k != "catalogue_description_fr"}
        errors = self.errors(manifest=manifest)
        self.assertTrue(any("catalogue_description_fr" in e for e in errors), errors)

    def test_eyebrow_must_be_the_category_in_each_language(self) -> None:
        errors = self.errors(fr=FR_OK.replace("Outils pour développeurs", "Developer Tools"))
        self.assertTrue(any("eyebrow" in e for e in errors), errors)

    def test_layout_count_must_be_true(self) -> None:
        errors = self.errors(en=EN_OK.replace("3 layouts", "7 layouts"))
        self.assertTrue(any("callout" in e for e in errors), errors)

    def test_readme_row_must_match(self) -> None:
        errors = self.errors(readme=README_OK.replace("a reading column", "a calm column"))
        self.assertTrue(any("README" in e for e in errors), errors)

    def test_llms_entry_must_match(self) -> None:
        errors = self.errors(llms=LLMS_OK.replace("a reading column", "serif"))
        self.assertTrue(any("llms.txt" in e for e in errors), errors)

    def test_toml_name_must_be_the_brand(self) -> None:
        errors = self.errors(toml=TOML_OK.replace('"Research"', '"Essays"'))
        self.assertTrue(any("theme.toml" in e for e in errors), errors)

    def test_toml_description_must_match(self) -> None:
        errors = self.errors(toml=TOML_OK.replace("Long description.", "Old description."))
        self.assertTrue(any("theme.toml description" in e for e in errors), errors)

    def test_french_no_break_space_rides_as_an_entity(self) -> None:
        # The build strips a literal U+00A0; only the entity survives.
        manifest = {**MANIFEST, "catalogue_description_fr": "Thème d’essais\u00a0: une colonne de lecture."}
        entity = FR_OK.replace("d’essais : une", "d’essais&nbsp;: une").replace("démo\u00a0:", "démo&nbsp;:")
        literal = FR_OK.replace("d’essais : une", "d’essais\u00a0: une")
        self.assertEqual(self.errors(manifest=manifest, fr=entity), [])
        self.assertTrue(self.errors(manifest=manifest, fr=literal))

    def test_missing_card_fails(self) -> None:
        errors = self.errors(en="")
        self.assertTrue(any("no card" in e for e in errors), errors)

    def test_sync_repairs_every_place(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self.repo(
                Path(tmp),
                en=EN_OK.replace("<h3>Research</h3>", "<h3>Essays</h3>").replace("3 layouts", "7 layouts"),
                fr=FR_OK.replace("Outils pour développeurs", "Developer Tools").replace("une colonne", "x"),
                readme=README_OK.replace("a reading column", "old"),
                llms=LLMS_OK.replace("a reading column", "old"),
                toml=TOML_OK.replace('"Research"', '"Essays"').replace("Long", "Old"),
            )
            gc.sync(root)
            self.assertEqual(gc.check(root), [])
            self.assertEqual((root / "README.md").read_text(), README_OK)


if __name__ == "__main__":
    unittest.main()
