#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The gallery says what each theme is, from the theme's own manifest.

Each theme's card on the gallery home page (English and French), its row
in README.md, its entry in llms.txt and the name in its theme.toml are
copies of facts its theme.json holds. They were typed independently and
drifted: cards described themes as they were before a redesign (a cycling
site that is now a product launch page, an MCP test tool that is now a
desktop app), a French eyebrow stayed in English and broke the category
filter, and layout counts were stale.

theme.json is the one source:
  brand        display_name, else title, else the slug capitalised; it must
               be the slug (theme names are one-word keywords)
  eyebrow      category (French from CATEGORY_FR)
  subhead      catalogue_description / catalogue_description_fr
  callout      "<n> layouts · use_case" / "<n> gabarits · use_case_fr",
               n = page templates in _layouts/ (every .html but the
               base, header and footer partials)
  theme.toml   name = brand, description = theme.json description

`check(root)` lists every place that disagrees; `sync(root)` rewrites them
(`python3 scripts/gallery_cards.py sync`). validate.py runs the check.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from html import escape
from pathlib import Path

ORIGIN = "https://themes.static-site-generator.com"
CATEGORY_FR = {
    "Marketing": "Marketing",
    "Developer Tools": "Outils pour développeurs",
    "Portfolio": "Portfolio",
    "Publication": "Publication",
    "Blog": "Blog",
    "Documentation": "Documentation",
}
PARTIALS = frozenset({"base.html", "header.html", "footer.html"})
LOCALES = {
    "en": {"file": "showcase/content/index.md", "desc": "catalogue_description", "use": "use_case",
           "layouts": "layouts", "demo": "View demo: {}", "alt": "Preview of the {} theme home page."},
    "fr": {"file": "showcase/content/fr/index.md", "desc": "catalogue_description_fr", "use": "use_case_fr",
           "layouts": "gabarits", "demo": "Voir la démo\u00a0: {}", "alt": "Aperçu de la page d’accueil du thème {}."},
}
FIELDS = {
    "eyebrow": re.compile(r'(<p class="eyebrow">)(.*?)(</p>)'),
    "name": re.compile(r"(<h3>)(.*?)(</h3>)"),
    "subhead": re.compile(r'(<p class="tile-subhead">)(.*?)(</p>)', re.DOTALL),
    "callout": re.compile(r'(<p class="tile-callout">)(.*?)(</p>)'),
    "demo label": re.compile(r'(<a class="button" href="[^"]*" aria-label=")(.*?)(")'),
    "preview alt": re.compile(r'(<img [^>]*alt=")(.*?)(")'),
}


def themes(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / "themes").glob("*/theme.json"))


def manifest(theme: Path) -> dict:
    return json.loads((theme / "theme.json").read_text(encoding="utf-8"))


def brand(theme: Path, data: dict) -> str:
    return data.get("display_name") or data.get("title") or theme.name.capitalize()


def layout_count(theme: Path) -> int:
    return sum(1 for p in (theme / "_layouts").glob("*.html") if p.name not in PARTIALS)


def expected(theme: Path, locale: str) -> dict[str, str]:
    """The card fields theme.json implies, HTML-escaped as the page holds them."""
    data, spec = manifest(theme), LOCALES[locale]
    name = brand(theme, data)
    category = data.get("category", "")
    fields = {
        "eyebrow": CATEGORY_FR.get(category, category) if locale == "fr" else category,
        "name": name,
        "subhead": data.get(spec["desc"], ""),
        "callout": f"{layout_count(theme)} {spec['layouts']} · {data.get(spec['use'], '')}",
        "demo label": spec["demo"].format(name),
        "preview alt": spec["alt"].format(name),
    }
    # The build's minifier turns a literal U+00A0 into a plain space, so the
    # no-break spaces French typography needs before ":" ride as entities.
    return {key: escape(value, quote=False).replace("\u00a0", "&nbsp;") for key, value in fields.items()}


def squash(text: str) -> str:
    """Collapse source line breaks and indentation, but not the no-break
    spaces French typography puts before a colon."""
    return re.sub(r"[ \t\r\n]+", " ", text).strip()


def card_block(page: str, slug: str) -> re.Match | None:
    return re.search(rf'<article\b[^>]*data-tile-id="{re.escape(slug)}".*?</article>', page, re.DOTALL)


def manifest_errors(theme: Path) -> list[str]:
    data, errors = manifest(theme), []
    name = brand(theme, data)
    if name.lower() != theme.name:
        errors.append(f"{theme.name}: brand {name!r} is not the slug; a theme's name is its one-word keyword")
    for key in ("category", "catalogue_description", "catalogue_description_fr", "use_case", "use_case_fr"):
        if not data.get(key):
            errors.append(f"{theme.name}: theme.json has no {key}")
    toml = tomllib.loads((theme / "theme.toml").read_text(encoding="utf-8"))
    if toml.get("name") != name:
        errors.append(f'{theme.name}: theme.toml name is not "{name}"')
    if toml.get("description") != data.get("description"):
        errors.append(f"{theme.name}: theme.toml description differs from theme.json")
    return errors


def card_errors(root: Path, theme: Path, locale: str) -> list[str]:
    rel = LOCALES[locale]["file"]
    block = card_block((root / rel).read_text(encoding="utf-8"), theme.name)
    if block is None:
        return [f"{rel}: no card for {theme.name}"]
    errors = []
    for field, want in expected(theme, locale).items():
        found = FIELDS[field].search(block.group(0))
        have = squash(found.group(2)) if found else None
        if have != want:
            source = LOCALES[locale]["desc"] if field == "subhead" else "theme.json"
            errors.append(f"{rel}: {theme.name} card {field} is {have!r}; {source} says {want!r}")
    return errors


def readme_row(theme: Path) -> str:
    data = manifest(theme)
    return f"| [{brand(theme, data)}](themes/{theme.name}/) | {data.get('category', '')} | {data.get('catalogue_description', '')} |"


def llms_line(theme: Path) -> str:
    data = manifest(theme)
    return f"- [{brand(theme, data)}]({ORIGIN}/{theme.name}/): {data.get('catalogue_description', '')}"


def listing_errors(root: Path, theme: Path) -> list[str]:
    errors = []
    readme = (root / "README.md").read_text(encoding="utf-8").splitlines()
    if readme_row(theme) not in readme:
        errors.append(f"README.md: {theme.name} row differs from theme.json")
    if llms_line(theme) not in (root / "llms.txt").read_text(encoding="utf-8").splitlines():
        errors.append(f"llms.txt: {theme.name} entry differs from theme.json")
    return errors


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for theme in themes(root):
        errors += manifest_errors(theme)
        for locale in LOCALES:
            errors += card_errors(root, theme, locale)
        errors += listing_errors(root, theme)
    return errors


def sync_card(page: str, theme: Path, locale: str) -> str:
    block = card_block(page, theme.name)
    if block is None:
        return page
    text = block.group(0)
    for field, want in expected(theme, locale).items():
        text = FIELDS[field].sub(lambda m, w=want: m.group(1) + w + m.group(3), text, count=1)
    return page[:block.start()] + text + page[block.end():]


def card_order(root: Path) -> list[Path]:
    page = (root / LOCALES["en"]["file"]).read_text(encoding="utf-8")
    order = re.findall(r'data-tile-id="([^"]+)"', page)
    return sorted(themes(root), key=lambda t: order.index(t.name) if t.name in order else len(order))


def sync_listings(root: Path) -> None:
    readme = root / "README.md"
    lines = readme.read_text(encoding="utf-8").splitlines(keepends=True)
    rows = {t.name: readme_row(t) for t in themes(root)}
    for i, line in enumerate(lines):
        slug = re.match(r"\| \[[^\]]*\]\(themes/([^/]+)/\)", line)
        if slug and slug.group(1) in rows:
            lines[i] = rows[slug.group(1)] + "\n"
    readme.write_text("".join(lines), encoding="utf-8")
    llms = root / "llms.txt"
    text = llms.read_text(encoding="utf-8")
    entries = "\n".join(llms_line(t) for t in card_order(root))
    llms.write_text(re.sub(r"(## Themes\n\n)(?:.*?\n)(?=\n## )", lambda m: m.group(1) + entries + "\n",
                           text, count=1, flags=re.DOTALL), encoding="utf-8")


def sync_toml(theme: Path) -> None:
    """theme.toml's name and description, from theme.json."""
    data, toml = manifest(theme), theme / "theme.toml"
    text = toml.read_text(encoding="utf-8")
    for key, value in (("name", brand(theme, data)), ("description", data.get("description", ""))):
        quoted = json.dumps(value, ensure_ascii=False)
        text = re.sub(rf"(?m)^{key} = .*$", lambda _m, q=quoted, k=key: f"{k} = {q}", text, count=1)
    toml.write_text(text, encoding="utf-8")


def sync(root: Path) -> None:
    for locale, spec in LOCALES.items():
        path = root / spec["file"]
        page = path.read_text(encoding="utf-8")
        for theme in themes(root):
            page = sync_card(page, theme, locale)
        path.write_text(page, encoding="utf-8")
    for theme in themes(root):
        sync_toml(theme)
    sync_listings(root)


def main(argv: list[str]) -> int:
    root = Path(__file__).resolve().parent.parent
    if argv[1:] == ["sync"]:
        sync(root)
    errors = check(root)
    for error in errors:
        print(f"  FAIL  {error}")
    print(f"gallery cards: {len(themes(root))} themes, {len(errors)} disagreement(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
