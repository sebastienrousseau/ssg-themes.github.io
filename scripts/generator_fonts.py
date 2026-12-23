#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Set the generator's own chrome in the Skeletonic stacks.

ssg injects two pieces of styling no theme writes: the search widget
(button, dialog, input, results; extracted to `_csp/<hash>.css`) and the
syntax highlighter (`highlight.<hash>.css`). Their families are the
generator's, not Skeletonic's: `-apple-system,system-ui,sans-serif` for the
search and a mono stack with "SF Mono" and "Liberation Mono" for code. A
visitor saw a second family in the search dialog and in every highlighted
code block of every theme, which scripts/font_stack.py cannot see because
it reads theme sources, and tests/aaa/fonts.mjs measured.

This replaces exactly those two generator families with the Skeletonic
system and mono stacks, in the built files only. A changed file gets a new
content-derived name, because the old name is cached as immutable, and
every page that pins it gets the new name and `integrity`. Idempotent: a
second run finds nothing to replace. The upstream fix belongs in ssg.

Usage: generator_fonts.py [public]
"""
from __future__ import annotations

import base64
import hashlib
import re
import sys
from pathlib import Path

SYSTEM = '-apple-system, system-ui, "SF Pro Text", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif'
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
# The generator's families, as it minifies them, and their replacements.
REPLACE = {
    "-apple-system,system-ui,sans-serif": SYSTEM,
    'ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace': MONO,
}
FAMILY_RE = re.compile(r"(font-family:\s*)([^;}!]+)")
TAG_RE = re.compile(r"<(?:link|script)\b[^>]*>", re.IGNORECASE)
URL_RE = re.compile(r'\b(?:href|src)="([^"]+)"')
INTEGRITY_RE = re.compile(r'\bintegrity="[^"]*"')
HASHED_RE = re.compile(r"^(highlight\.)?([0-9a-f]{8,})(\.css)$")
TEXT_SUFFIXES = {".html", ".js", ".json", ".txt", ".xml", ".webmanifest", ""}


def rewrite(css: str) -> str:
    """`css` with the generator's families replaced by the Skeletonic stacks."""
    def swap(match: re.Match) -> str:
        value = match.group(2).strip()
        return match.group(1) + REPLACE.get(value, match.group(2))
    return FAMILY_RE.sub(swap, css)


def sri(data: bytes) -> str:
    return "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")


def new_name(name: str, data: bytes) -> str:
    """A content-derived name of the same shape, or the name itself."""
    match = HASHED_RE.match(name)
    if not match:
        return name
    prefix, digest, suffix = match.groups()
    return f"{prefix or ''}{hashlib.sha256(data).hexdigest()[:len(digest)]}{suffix}"


def generator_css(public: Path) -> list[Path]:
    """The search widget and highlighter stylesheets the generator wrote."""
    found = [p for p in public.rglob("_csp/*.css") if "#ssg-search" in p.read_text(errors="replace")]
    found += list(public.rglob("highlight*.css"))
    return sorted(set(found))


def repin(page: Path, renamed: dict[str, str], pins: dict[str, str]) -> bool:
    """Point one text file at the renamed files; refresh their integrity."""
    text = page.read_text(encoding="utf-8", errors="surrogateescape")
    updated = text
    for old, new in renamed.items():
        updated = updated.replace(old, new)
    if page.suffix == ".html":
        def fix(match: re.Match) -> str:
            tag = match.group(0)
            url = URL_RE.search(tag)
            name = url.group(1).rsplit("/", 1)[-1].split("?")[0] if url else ""
            if name in pins and INTEGRITY_RE.search(tag):
                tag = INTEGRITY_RE.sub(f'integrity="{pins[name]}"', tag)
            return tag
        updated = TAG_RE.sub(fix, updated)
    if updated == text:
        return False
    page.write_text(updated, encoding="utf-8", errors="surrogateescape")
    return True


def run(public: Path) -> tuple[int, int]:
    """Rewrite, rename and re-pin. Returns (files rewritten, pages updated)."""
    renamed: dict[str, str] = {}
    pins: dict[str, str] = {}
    changed = 0
    for path in generator_css(public):
        css = path.read_text(encoding="utf-8")
        fixed = rewrite(css)
        if fixed == css:
            continue
        data = fixed.encode("utf-8")
        name = new_name(path.name, data)
        target = path.with_name(name)
        target.write_bytes(data)
        if target != path:
            path.unlink()
            renamed[path.name] = name
        pins[name] = sri(data)
        changed += 1
    if not changed:
        return 0, 0
    pages = 0
    for page in public.rglob("*"):
        if page.is_file() and page.suffix in TEXT_SUFFIXES and page.name != "CNAME":
            pages += repin(page, renamed, pins)
    return changed, pages


def main(argv: list[str]) -> int:
    public = Path(argv[1] if len(argv) > 1 else "public")
    if not public.is_dir():
        print(f"generator_fonts: {public} is not a directory", file=sys.stderr)
        return 1
    files, pages = run(public)
    print(f"generator fonts: {files} stylesheet(s) set in the Skeletonic stacks, {pages} file(s) re-pinned")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
