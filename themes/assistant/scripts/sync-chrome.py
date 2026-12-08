#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the theme's chrome keys into every page's front matter.

The layouts come from the Assistant theme in ssg-themes.github.io and
carry no site of their own: the brand, the links, the sidebar and every
interface label are front matter. ssg 0.0.77 gives layouts no site-wide
variables and no nested front matter, so each page carries the flat keys
itself. This script keeps them in one place, chrome/chrome.toml (with the
sidebar in chrome/sidebar.html), and writes them into a marked block at the
end of each page's front matter:

    # Theme chrome: written by scripts/sync-chrome.py ...
    key: "value"
    # End of theme chrome.

A page's locale is its first content directory when that names a locale
in the config, and the default locale otherwise. Keys are merged in this
order, later wins: [all], [locale.<code>], [layout.<layout>.<code>],
then [[paths]] entries whose glob matches the page path below its locale.

Usage: sync-chrome.py [--check] [--config chrome/chrome.toml] [--content content]
  --check  write nothing; exit 1 if any page is out of date.

Idempotent: a second run changes nothing. Standard library only.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
import tomllib
from pathlib import Path

BEGIN = "# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there."
END = "# End of theme chrome."
LAYOUT = re.compile(r'^layout:\s*"?([^"\n]+)"?\s*$', re.MULTILINE)


def load_config(path: Path) -> dict:
    """Reads the config and resolves `@file` values relative to it."""
    config = tomllib.loads(path.read_text(encoding="utf-8"))
    for table in _tables(config):
        for key, value in table.items():
            if isinstance(value, str) and value.startswith("@"):
                text = (path.parent / value[1:]).read_text(encoding="utf-8")
                table[key] = " ".join(line.strip() for line in text.splitlines() if line.strip())
    return config


def _tables(config: dict) -> list[dict]:
    tables = [config.get("all", {})]
    tables += list(config.get("locale", {}).values())
    for per_locale in config.get("layout", {}).values():
        tables += list(per_locale.values())
    tables += [entry.get("keys", {}) for entry in config.get("paths", [])]
    return tables


def page_locale(rel: Path, config: dict) -> tuple[str, str]:
    """Returns (locale, path below the locale) for a content-relative path."""
    parts = rel.with_suffix("").parts
    if len(parts) > 1 and parts[0] in config["locales"]:
        return parts[0], "/".join(parts[1:])
    return config["default"], "/".join(parts)


def keys_for(rel: Path, layout: str, config: dict) -> dict[str, str]:
    locale, below = page_locale(rel, config)
    merged: dict[str, str] = {}
    merged.update(config.get("all", {}))
    merged.update(config.get("locale", {}).get(locale, {}))
    merged.update(config.get("layout", {}).get(layout, {}).get(locale, {}))
    for entry in config.get("paths", []):
        if any(fnmatch.fnmatch(below, pattern) for pattern in entry["match"]):
            merged.update(entry.get("keys", {}))
    return merged


def render_block(keys: dict[str, str]) -> list[str]:
    lines = [BEGIN]
    lines += [f"{key}: {json.dumps(str(value), ensure_ascii=False)}" for key, value in keys.items()]
    return lines + [END]


def rewrite(text: str, keys: dict[str, str]) -> str:
    """Replaces the chrome block (and any stray copy of its keys)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("no front matter")
    close = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    head = _strip_block(lines[1:close], set(keys))
    while head and not head[-1].strip():
        head.pop()
    return "\n".join([lines[0], *head, "", *render_block(keys), *lines[close:]])


def _strip_block(head: list[str], managed: set[str]) -> list[str]:
    out: list[str] = []
    inside = False
    for line in head:
        if line == BEGIN:
            inside = True
        elif line == END:
            inside = False
        elif not inside and line.partition(":")[0] not in managed:
            out.append(line)
    return out


def sync(content: Path, config: dict, check: bool) -> list[Path]:
    stale: list[Path] = []
    for page in sorted(content.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        match = LAYOUT.search(text)
        layout = match.group(1).strip() if match else "page"
        new = rewrite(text, keys_for(page.relative_to(content), layout, config))
        if new != text:
            stale.append(page)
            if not check:
                page.write_text(new, encoding="utf-8")
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--config", default="chrome/chrome.toml", type=Path)
    parser.add_argument("--content", default="content", type=Path)
    args = parser.parse_args()
    stale = sync(args.content, load_config(args.config), args.check)
    if args.check and stale:
        for page in stale:
            print(f"sync-chrome: {page} is out of date with {args.config}")
        print("sync-chrome: run `python3 scripts/sync-chrome.py` and commit the result")
        return 1
    verb = "would update" if args.check else "updated"
    print(f"sync-chrome: {verb} {len(stale)} page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
