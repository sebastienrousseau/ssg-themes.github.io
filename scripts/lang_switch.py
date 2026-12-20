#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Keep every theme's language selector on the one shared source.

The selector (a pill toggle with the beonux `language` glyph and the
current code, opening a menu of "English (UK)" and "Français (France)",
each followed by its round beonux flag) lives once, in
`shared/lang-switch/`:

    lang-switch.html  the markup, with @@SLOT@@ placeholders for the SVGs
    lang-switch.css   the styles, between lang-switch:start/end markers
    lang-switch.js    Escape and outside-click, between the same markers

`sync` writes them into every bilingual theme:

    themes/<t>/_layouts/partials/lang-switch.html   the markup, SVGs inlined
    themes/<t>/_layouts/styles.css                  the CSS block
    themes/<t>/_layouts/main.js                     the JS block

The SVGs are inlined, minus their <title> (the same normalisation the
theme-mark check uses), so no image request leaves the theme's origin.
Their masters are on CloudCDN (`clients/beonux-icons/v1/flags/<code>.svg`
and `glyphs/language.svg`); scripts/cloudcdn_images.py holds the inlined
copies to them byte for byte. `sync` reads them from CLOUDCDN_ROOT, or
from `--flags DIR` while a flag release is not yet on CloudCDN.

`check` (run by validate.py) fails when a theme's copy drifts from the
source: the partial's markup, the CSS block or the JS block, or when two
themes inline different drawings. A theme places the selector with
`{{> partials/lang-switch}}` and sets three colours on `.ap-lang` outside
the shared block: --ap-lang-surface, --ap-lang-ink and --ap-lang-focus.
Every page supplies lang_code, lang_change, label_langs, en_current and
fr_current in its front matter.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
THEMES = REPO / "themes"
SHARED = REPO / "shared" / "lang-switch"
PARTIAL = Path("_layouts") / "partials" / "lang-switch.html"
INCLUDE = "{{> partials/lang-switch}}"

# Themes that may not carry the shared selector yet (a redesign in flight
# adopts it when it lands); the set must end empty.
PENDING: frozenset[str] = frozenset()

# Placeholder -> the CloudCDN master it is inlined from, relative to
# clients/beonux-icons/v1/.
SLOTS: dict[str, str] = {
    "GLYPH_LANGUAGE": "glyphs/language.svg",
    "FLAG_GB": "flags/gb.svg",
    "FLAG_FR": "flags/fr.svg",
}
SLOT_RE = re.compile(r"@@([A-Z_]+)@@")
INLINE_SVG = re.compile(
    r'(<span class="ap-lang-(?:globe|flag)" aria-hidden="true">)(<svg\b.*?</svg>)(</span>)',
    re.DOTALL,
)
TITLE_RE = re.compile(rb"<title>[^<]*</title>")
BLOCK = re.compile(r"/\* lang-switch:start.*?/\* lang-switch:end \*/\n?", re.DOTALL)
# Fragments of the selectors this one replaced; none may survive.
LEGACY = ("\U0001F310", "ap-lang-menu-grid", "lang-switch-menu", 'id="langMenu"')


def inline_svg(master: bytes) -> str:
    """The inline copy of a master: the file without its <title>."""
    return TITLE_RE.sub(b"", master, count=1).strip().decode("utf-8")


def template() -> str:
    return (SHARED / "lang-switch.html").read_text(encoding="utf-8")


def shared_block(name: str) -> str:
    return (SHARED / name).read_text(encoding="utf-8")


def slots_in(text: str) -> list[str]:
    return SLOT_RE.findall(text)


def render(source: str, svgs: dict[str, str]) -> str:
    """The partial: the template with each slot replaced by its SVG."""
    return SLOT_RE.sub(lambda m: svgs[m.group(1)], source)


def inlined(partial: str) -> list[str]:
    """The SVGs a rendered partial inlines, in document order."""
    return [m.group(2) for m in INLINE_SVG.finditer(partial)]


def normalise(partial: str, source: str) -> str:
    """Put the template's placeholders back where a partial inlines SVGs."""
    names = iter(slots_in(source))
    return INLINE_SVG.sub(lambda m: f"{m.group(1)}@@{next(names, 'EXTRA')}@@{m.group(3)}",
                          partial)


def slot_svgs(partial: str, source: str) -> dict[str, str]:
    return dict(zip(slots_in(source), inlined(partial)))


# The per-page values the partial reads, for pages no template renders
# (the generator's own taxonomy listings; see enrich_taxonomy.py).
PAGE_VALUES = {
    "en": {"lang_code": "EN", "lang_change": "Change language", "label_langs": "Language",
           "en_current": ' aria-current="true"', "fr_current": ""},
    "fr": {"lang_code": "FR", "lang_change": "Changer de langue", "label_langs": "Langue",
           "en_current": "", "fr_current": ' aria-current="true"'},
}


def fill(partial: str, lang: str, site_path: str) -> str:
    """The partial with its template variables resolved for one page."""
    values = dict(PAGE_VALUES.get(lang, PAGE_VALUES["en"]), site_path=site_path)
    return re.sub(r"\{\{!?([a-z_]+)\}\}", lambda m: values[m.group(1)], partial)


def is_bilingual(theme: Path) -> bool:
    """Whether a theme builds French pages: an [i18n] locale, content/fr/,
    or a French edition landing page (content/fr.md)."""
    content = theme / "content"
    if (content / "fr").is_dir() or (content / "fr.md").is_file():
        return True
    config = theme / "ssg.toml"
    if not config.is_file():
        return False
    data = tomllib.loads(config.read_text(encoding="utf-8"))
    return "fr" in data.get("i18n", {}).get("locales", [])


def in_scope(themes: Path = THEMES, pending: frozenset[str] = PENDING) -> list[Path]:
    return [
        path for path in sorted(themes.iterdir())
        if path.is_dir() and path.name not in pending and is_bilingual(path)
    ]


def replace_block(text: str, block: str) -> str:
    """Swap the marked block for `block`, or append it at the end."""
    if BLOCK.search(text):
        return BLOCK.sub(lambda _m: block, text, count=1)
    return text.rstrip("\n") + "\n\n" + block


def layout_texts(theme: Path) -> dict[Path, str]:
    layouts = theme / "_layouts"
    return {path: path.read_text(encoding="utf-8")
            for path in sorted(layouts.rglob("*.html"))}


def check_theme(theme: Path, source: str, css: str, js: str) -> list[str]:
    """Why a theme's selector differs from the shared source."""
    name = theme.name
    partial = theme / PARTIAL
    if not partial.is_file():
        return [f"{name}: missing {PARTIAL}"]
    errors: list[str] = []
    text = partial.read_text(encoding="utf-8")
    if normalise(text, source) != source:
        errors.append(f"{name}: {PARTIAL} differs from shared/lang-switch/lang-switch.html")
    layouts = layout_texts(theme)
    if not any(INCLUDE in body for path, body in layouts.items() if path != partial):
        errors.append(f"{name}: no layout includes {INCLUDE}")
    for path, body in layouts.items():
        for fragment in LEGACY:
            if fragment in body:
                errors.append(f"{name}: {path.relative_to(theme)} keeps the old "
                              f"selector ({fragment!r})")
    for filename, block in (("styles.css", css), ("main.js", js)):
        target = theme / "_layouts" / filename
        body = target.read_text(encoding="utf-8") if target.is_file() else ""
        if body.count(block) != 1:
            errors.append(f"{name}: _layouts/{filename} must hold the shared "
                          f"shared/lang-switch block exactly once (run sync)")
    return errors


def check(themes: Path = THEMES, pending: frozenset[str] = PENDING,
          shared: Path = SHARED) -> list[str]:
    """Every fault across the bilingual themes; empty when all agree."""
    source = (shared / "lang-switch.html").read_text(encoding="utf-8")
    css = (shared / "lang-switch.css").read_text(encoding="utf-8")
    js = (shared / "lang-switch.js").read_text(encoding="utf-8")
    errors: list[str] = []
    drawings: dict[str, set[str]] = {}
    for theme in in_scope(themes, pending):
        errors.extend(check_theme(theme, source, css, js))
        partial = theme / PARTIAL
        if partial.is_file():
            for slot, svg in slot_svgs(partial.read_text(encoding="utf-8"), source).items():
                drawings.setdefault(slot, set()).add(svg)
    errors.extend(f"themes inline {len(found)} different {slot} drawings"
                  for slot, found in sorted(drawings.items()) if len(found) > 1)
    for name in sorted(pending):
        if (themes / name / PARTIAL).is_file():
            errors.append(f"{name}: adopted the partial, remove it from PENDING")
    return errors


def masters(cdn: Path, flags: Path | None) -> dict[str, str]:
    base = cdn / "clients" / "beonux-icons" / "v1"
    svgs: dict[str, str] = {}
    for slot, rel in SLOTS.items():
        path = base / rel
        if flags is not None and rel.startswith("flags/"):
            path = flags / Path(rel).name
        if not path.is_file():
            raise SystemExit(f"error: {path} not found")
        svgs[slot] = inline_svg(path.read_bytes())
    return svgs


def sync(themes: Path, cdn: Path, flags: Path | None) -> int:
    svgs = masters(cdn, flags)
    partial = render(template(), svgs)
    css, js = shared_block("lang-switch.css"), shared_block("lang-switch.js")
    for theme in in_scope(themes):
        target = theme / PARTIAL
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(partial, encoding="utf-8")
        for filename, block in (("styles.css", css), ("main.js", js)):
            path = theme / "_layouts" / filename
            path.write_text(replace_block(path.read_text(encoding="utf-8"), block),
                            encoding="utf-8")
        print(f"lang-switch: synced {theme.name}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("sync", help="write the shared selector into every bilingual theme")
    run.add_argument("--flags", type=Path, help="directory holding gb.svg and fr.svg "
                     "(default: the CloudCDN checkout)")
    sub.add_parser("check", help="fail when a theme's copy drifts from the source")
    args = parser.parse_args(argv)
    if args.command == "sync":
        default = REPO.parents[1] / "JavaScript" / "cloudcdn.pro"
        cdn = Path(os.environ.get("CLOUDCDN_ROOT", default)).expanduser().resolve()
        return sync(THEMES, cdn, args.flags)
    errors = check()
    for error in errors:
        print(f"LANG SWITCH  {error}")
    if errors:
        print(f"lang-switch: FAIL — {len(errors)} fault(s)", file=sys.stderr)
        return 1
    print(f"lang-switch: PASS — {len(in_scope())} theme(s) share the selector")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
