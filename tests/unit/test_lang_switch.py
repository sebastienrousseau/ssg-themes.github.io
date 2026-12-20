# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the shared language selector (scripts/lang_switch.py) and
the CloudCDN check on the SVGs it inlines (scripts/cloudcdn_images.py)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import cloudcdn_images
import lang_switch

SOURCE = (
    '<details class="ap-lang"><summary>'
    '<span class="ap-lang-globe" aria-hidden="true">@@GLYPH_LANGUAGE@@</span>{{lang_code}}</summary>'
    '<a class="ap-lang-item" href="{{site_path}}" data-lang="en"{{!en_current}}>English (UK)'
    '<span class="ap-lang-flag" aria-hidden="true">@@FLAG_GB@@</span></a>'
    '<a class="ap-lang-item" href="{{site_path}}fr/" data-lang="fr"{{!fr_current}}>Français (France)'
    '<span class="ap-lang-flag" aria-hidden="true">@@FLAG_FR@@</span></a></details>\n'
)
CSS = "/* lang-switch:start */\n.ap-lang { position: relative; }\n/* lang-switch:end */\n"
JS = "/* lang-switch:start */\n(function () {})();\n/* lang-switch:end */\n"
MASTERS = {
    "glyphs/language.svg": b'<svg viewBox="0 0 24 24"><title>Language</title><path d="M4 4h16"/></svg>\n',
    "flags/gb.svg": b'<svg viewBox="0 0 24 24"><title>United Kingdom flag</title><circle r="11"/></svg>\n',
    "flags/fr.svg": b'<svg viewBox="0 0 24 24"><title>France flag</title><rect width="7"/></svg>\n',
}
SVGS = {
    "GLYPH_LANGUAGE": '<svg viewBox="0 0 24 24"><path d="M4 4h16"/></svg>',
    "FLAG_GB": '<svg viewBox="0 0 24 24"><circle r="11"/></svg>',
    "FLAG_FR": '<svg viewBox="0 0 24 24"><rect width="7"/></svg>',
}


def shared(root: Path) -> Path:
    path = root / "shared"
    path.mkdir()
    (path / "lang-switch.html").write_text(SOURCE)
    (path / "lang-switch.css").write_text(CSS)
    (path / "lang-switch.js").write_text(JS)
    return path


def theme(root: Path, name: str, *, partial: str | None = None, css: str = CSS,
          header: str = "<header>{{> partials/lang-switch}}</header>",
          french: bool = True) -> Path:
    path = root / "themes" / name
    (path / "_layouts" / "partials").mkdir(parents=True)
    if french:
        (path / "content" / "fr").mkdir(parents=True)
    rendered = lang_switch.render(SOURCE, SVGS) if partial is None else partial
    (path / "_layouts" / "partials" / "lang-switch.html").write_text(rendered)
    (path / "_layouts" / "header.html").write_text(header)
    (path / "_layouts" / "styles.css").write_text(".brand {}\n\n" + css)
    (path / "_layouts" / "main.js").write_text("init();\n\n" + JS)
    return path


def cdn(root: Path, *, flags: bool) -> Path:
    base = root / "cdn" / "clients" / "beonux-icons" / "v1"
    for rel, data in MASTERS.items():
        if rel.startswith("flags/") and not flags:
            continue
        (base / rel).parent.mkdir(parents=True, exist_ok=True)
        (base / rel).write_bytes(data)
    return root / "cdn"


class SharedSelector(unittest.TestCase):
    def check(self, root: Path, pending: frozenset[str] = frozenset()) -> list[str]:
        return lang_switch.check(root / "themes", pending, root / "shared")

    def test_synced_themes_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            theme(root, "blog")
            theme(root, "saas")
            self.assertEqual(self.check(root), [])

    def test_french_edition_page_makes_a_theme_bilingual(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "payments"
            (site / "content").mkdir(parents=True)
            self.assertFalse(lang_switch.is_bilingual(site))
            (site / "content" / "fr.md").write_text("---\ntitle: Paiements\n---\n", encoding="utf-8")
            self.assertTrue(lang_switch.is_bilingual(site))

    def test_inline_svg_drops_only_the_title(self) -> None:
        self.assertEqual(lang_switch.inline_svg(MASTERS["flags/gb.svg"]), SVGS["FLAG_GB"])

    def test_render_then_normalise_round_trips(self) -> None:
        rendered = lang_switch.render(SOURCE, SVGS)
        self.assertNotIn("@@", rendered)
        self.assertEqual(lang_switch.normalise(rendered, SOURCE), SOURCE)
        self.assertEqual(lang_switch.slot_svgs(rendered, SOURCE), SVGS)

    def test_edited_markup_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            edited = lang_switch.render(SOURCE.replace("English (UK)", "English"), SVGS)
            theme(root, "blog", partial=edited)
            self.assertEqual(self.check(root), [
                ("blog: _layouts/partials/lang-switch.html differs from "
                 "shared/lang-switch/lang-switch.html")])

    def test_drifted_css_block_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            theme(root, "blog", css=CSS.replace("relative", "static"))
            errors = self.check(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("styles.css must hold the shared", errors[0])

    def test_two_drawings_of_one_flag_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            theme(root, "blog")
            other = dict(SVGS, FLAG_FR='<svg viewBox="0 0 24 24"><rect width="8"/></svg>')
            theme(root, "saas", partial=lang_switch.render(SOURCE, other))
            self.assertEqual(self.check(root), ["themes inline 2 different FLAG_FR drawings"])

    def test_unplaced_partial_and_old_globe_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            theme(root, "blog", header="<header><span>\U0001F310</span></header>")
            errors = self.check(root)
            self.assertIn("blog: no layout includes {{> partials/lang-switch}}", errors)
            self.assertTrue(any("keeps the old selector" in e for e in errors))

    def test_english_only_and_pending_themes_are_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            theme(root, "club", partial="", french=False)
            (root / "themes" / "docs" / "content" / "fr").mkdir(parents=True)
            self.assertEqual(self.check(root, frozenset({"docs"})), [])

    def test_pending_theme_that_adopted_the_partial_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shared(root)
            theme(root, "docs")
            self.assertEqual(self.check(root, frozenset({"docs"})),
                             ["docs: adopted the partial, remove it from PENDING"])

    def test_fill_resolves_page_values(self) -> None:
        filled = lang_switch.fill(SOURCE, "fr", "/blog/")
        self.assertIn('href="/blog/fr/" data-lang="fr" aria-current="true"', filled)
        self.assertIn('href="/blog/" data-lang="en">', filled)
        self.assertNotIn("{{", filled)

    def test_replace_block_appends_then_swaps(self) -> None:
        once = lang_switch.replace_block("a {}\n", CSS)
        self.assertEqual(once, "a {}\n\n" + CSS)
        self.assertEqual(lang_switch.replace_block(once, CSS.replace("relative", "static")),
                         "a {}\n\n" + CSS.replace("relative", "static"))


class InlinedSvgsOnCloudCdn(unittest.TestCase):
    def run_check(self, *, flags: bool, pending: frozenset[str],
                  partial: str | None = None) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            theme(root, "blog", partial=partial)
            return cloudcdn_images.check_lang_svgs(
                root / "themes", cdn(root, flags=flags), pending, SOURCE)

    def test_pending_flags_pass_before_the_release(self) -> None:
        self.assertEqual(self.run_check(flags=False, pending=frozenset({"gb", "fr"})), [])

    def test_unpublished_flag_not_pending_fails(self) -> None:
        self.assertEqual(self.run_check(flags=False, pending=frozenset({"gb"})),
                         ["blog: no CloudCDN master for flags/fr.svg"])

    def test_published_flags_must_leave_the_pending_set(self) -> None:
        self.assertEqual(self.run_check(flags=True, pending=frozenset({"gb", "fr"})), [
            "flags/fr.svg is on CloudCDN, remove 'fr' from FLAGS_PENDING",
            "flags/gb.svg is on CloudCDN, remove 'gb' from FLAGS_PENDING"])

    def test_published_flags_match(self) -> None:
        self.assertEqual(self.run_check(flags=True, pending=frozenset()), [])

    def test_edited_inline_copy_fails(self) -> None:
        edited = lang_switch.render(SOURCE, dict(SVGS, FLAG_GB='<svg><circle r="10"/></svg>'))
        self.assertEqual(self.run_check(flags=True, pending=frozenset(), partial=edited), [
            ("blog: inlined flags/gb.svg does not match its CloudCDN master "
             "(re-run scripts/lang_switch.py sync)")])

    def test_glyph_is_never_pending(self) -> None:
        edited = lang_switch.render(SOURCE, dict(SVGS, GLYPH_LANGUAGE="<svg/>"))
        errors = self.run_check(flags=False, pending=frozenset({"gb", "fr"}), partial=edited)
        self.assertEqual(len(errors), 1)
        self.assertIn("glyphs/language.svg does not match", errors[0])


if __name__ == "__main__":
    unittest.main()
