#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""README.md, llms.txt and theme.toml say what each theme.json says.

They were typed by hand once and drifted: rows described themes as they
were before a redesign. theme.json is the one source:
  brand        display_name, else title, else the slug capitalised; it must
               be the slug (theme names are one-word keywords)
  README.md    a row per theme, A to Z: its page, what it is, what it is for
  llms.txt     a line per theme, A to Z
  theme.toml   name = brand, description = theme.json description

The gallery's own pages are written from the same file at build time
(gallery_pages.py), so there is no copy there to compare.

`check(root)` lists every place that disagrees; `sync(root)` rewrites them
(`python3 scripts/gallery_cards.py sync`). validate.py runs the check.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ORIGIN = "https://themes.static-site-generator.com"
PARTIALS = frozenset({"base.html", "header.html", "footer.html"})


def themes(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / "themes").glob("*/theme.json"))


def manifest(theme: Path) -> dict:
    return json.loads((theme / "theme.json").read_text(encoding="utf-8"))


def brand(theme: Path, data: dict) -> str:
    return data.get("display_name") or data.get("title") or theme.name.capitalize()


def layout_count(theme: Path) -> int:
    return sum(1 for p in (theme / "_layouts").glob("*.html") if p.name not in PARTIALS)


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


def page_link(theme: Path) -> str:
    return f"[{brand(theme, manifest(theme))}]({ORIGIN}/themes/{theme.name}/)"


def readme_row(theme: Path) -> str:
    data = manifest(theme)
    return f"| {page_link(theme)} | {data.get('catalogue_description', '')} | {data.get('use_case', '')} |"


def llms_line(theme: Path) -> str:
    return f"- {page_link(theme)}: {manifest(theme).get('catalogue_description', '')}"


README_ROWS = re.compile(rf"(?:^\| \[[^\]]+\]\({re.escape(ORIGIN)}/themes/[^\n]*\n)+", re.MULTILINE)
LLMS_ROWS = re.compile(r"(?<=## Themes\n\n)(?:- .*\n)+")


def listings(root: Path) -> tuple[tuple[str, re.Pattern, str], ...]:
    """Each file, where its list is, and what the list must be, A to Z."""
    ordered = sorted(themes(root), key=lambda t: brand(t, manifest(t)).casefold())
    return (("README.md", README_ROWS, "".join(readme_row(t) + "\n" for t in ordered)),
            ("llms.txt", LLMS_ROWS, "".join(llms_line(t) + "\n" for t in ordered)))


def listing_errors(root: Path) -> list[str]:
    errors = []
    for name, rows, wanted in listings(root):
        found = rows.findall((root / name).read_text(encoding="utf-8"))
        if found != [wanted]:
            errors.append(f"{name}: its list of themes differs from the theme.json files, A to Z")
    return errors


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for theme in themes(root):
        errors += manifest_errors(theme)
    errors += listing_errors(root)
    return errors


def sync_listings(root: Path) -> None:
    for name, rows, wanted in listings(root):
        path = root / name
        path.write_text(rows.sub(lambda _m, w=wanted: w, path.read_text(encoding="utf-8"), count=1), encoding="utf-8")


def sync_toml(theme: Path) -> None:
    """theme.toml's name and description, from theme.json."""
    data, toml = manifest(theme), theme / "theme.toml"
    text = toml.read_text(encoding="utf-8")
    for key, value in (("name", brand(theme, data)), ("description", data.get("description", ""))):
        quoted = json.dumps(value, ensure_ascii=False)
        text = re.sub(rf"(?m)^{key} = .*$", lambda _m, q=quoted, k=key: f"{k} = {q}", text, count=1)
    toml.write_text(text, encoding="utf-8")


def sync(root: Path) -> None:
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
    print(f"gallery listings: {len(themes(root))} themes, {len(errors)} disagreement(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
