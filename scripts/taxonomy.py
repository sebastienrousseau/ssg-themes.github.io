#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What a theme is for (its category) and what its demo holds (its tags).

Categories and tags are listed in config/taxonomy.json. A theme names one
category in its theme.json. Its tags are read from the built demo, never
typed, so a tag cannot claim a feature the theme does not have, and a new
feature cannot go untagged.

Usage:  taxonomy.py [public]     print every theme's category and tags
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import NamedTuple

REPO = Path(__file__).resolve().parents[1]
MAIN = re.compile(r"<main\b.*</main>", re.DOTALL)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
JSON_LD = re.compile(r'<script type="?application/ld\+json"?>(.*?)</script>', re.DOTALL)
STUB = re.compile(r'http-equiv="?refresh', re.IGNORECASE)
PHOTO = re.compile(r"cloudcdn\.pro/([^\"'\s]+?)(?:-v\d+)?(?:-p?\d+)?\.(?:avif|webp|jpe?g|png)")
NOT_A_FEATURE = re.compile(r"(?:^|/)(?:404|made-with-static-site-generator)$")


def load(root: Path = REPO) -> dict:
    return json.loads((root / "config" / "taxonomy.json").read_text(encoding="utf-8"))


class Page(NamedTuple):
    """One built page: its <main>, its JSON-LD and all of its markup."""
    main: str
    data: str
    whole: str


def demo_pages(demo: Path) -> dict[str, Page]:
    """The demo's English pages, by path."""
    pages = {}
    for file in sorted(demo.rglob("index.html")):
        path = file.parent.relative_to(demo).as_posix()
        path = "" if path == "." else path
        if path == "fr" or path.startswith("fr/") or NOT_A_FEATURE.search(path):
            continue
        html = file.read_text(encoding="utf-8")
        if STUB.search(html):
            continue
        main = MAIN.search(html)
        pages[path] = Page(COMMENT.sub("", main.group(0) if main else ""), "\n".join(JSON_LD.findall(html)), html)
    return pages


def photographs(pages: dict[str, Page]) -> set[str]:
    """Every different photograph shown, whatever its size or format."""
    return {name for page in pages.values() for name in PHOTO.findall(page.main)}


def page_matches(rule: dict, path: str, page: Page) -> bool:
    """Whether one page meets every condition the rule sets."""
    fields = {"pages": path, "html": page.main, "page": page.whole, "data": page.data}
    if any(key in rule and not re.search(rule[key], text) for key, text in fields.items()):
        return False
    return len(re.findall(rule.get("html", ""), page.main)) >= rule.get("min", 1)


def has_tag(rule: dict, pages: dict[str, Page]) -> bool:
    if "any" in rule:
        return any(has_tag(option, pages) for option in rule["any"])
    if "photos" in rule:
        return len(photographs(pages)) >= rule["photos"]
    return any(page_matches(rule, path, page) for path, page in pages.items())


def tags(demo: Path, taxonomy: dict) -> list[str]:
    pages = demo_pages(demo)
    if not pages:
        raise ValueError(f"{demo}: no built pages to read tags from")
    return [tag for tag, rule in taxonomy["tags"].items() if has_tag(rule, pages)]


def check(root: Path = REPO) -> list[str]:
    """Every theme names one known category, and no category stands empty."""
    known, errors, used = load(root)["categories"], [], set()
    for manifest in sorted((root / "themes").glob("*/theme.json")):
        category = json.loads(manifest.read_text(encoding="utf-8")).get("category")
        used.add(category)
        if category not in known:
            errors.append(f"{manifest.parent.name}: category {category!r} is not in config/taxonomy.json")
    return errors + [f"config/taxonomy.json: no theme is in {name}" for name in sorted(set(known) - used)]


def main(argv: list[str]) -> int:
    public = Path(argv[1]) if len(argv) > 1 else REPO / "public"
    taxonomy = load()
    for manifest in sorted((REPO / "themes").glob("*/theme.json")):
        slug = manifest.parent.name
        category = json.loads(manifest.read_text(encoding="utf-8")).get("category", "")
        print(f"{slug:14} {category:18} {', '.join(tags(public / slug, taxonomy))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
