#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Writes the Markdown copies of the sample's guide pages and its llms.txt.

Each guide page names its Markdown copy in `markdown_url` (for example
`/guides/restore.md`); the doc layout links it as "View as Markdown" and
main.js copies it with "Copy page". This script derives those copies from
`content/`, so the page stays the single source: run it after editing a
guide page and commit what it writes under `assets/_root/`, which the build
publishes at the site root.

It also writes `llms.txt` (https://llmstxt.org/: an H1, a summary and link
lists, one per part of the manual) and `llms-full.txt` (every copy in
reading order). Their links are relative, so they resolve on a site root
and under the gallery path alike.

Usage: python3 themes/manual/tools/export_markdown.py
Standard library only.
"""
from __future__ import annotations

import re
from pathlib import Path

THEME = Path(__file__).resolve().parent.parent
CONTENT = THEME / "content"
OUT = THEME / "assets" / "_root"

PARTS = [
    ("start", "Get started (tutorial)"),
    ("guides", "Guides (how-to)"),
    ("concepts", "Concepts (explanation)"),
    ("reference", "Reference"),
]

CALLOUT = re.compile(
    r'<div class="callout[^"]*" role="note">\s*(.*?)\s*</div>', re.DOTALL
)


def front_matter(text: str) -> tuple[dict[str, str], str]:
    """Splits `key: "value"` front matter from the body."""
    _, head, body = text.split("---\n", 2)
    meta: dict[str, str] = {}
    for line in head.splitlines():
        key, _, value = line.partition(": ")
        value = value.strip()
        if value.startswith('"') and value.endswith('"'):
            value = value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        meta[key.strip()] = value
    return meta, body.strip()


def as_quote(match: re.Match[str]) -> str:
    """A callout becomes a blockquote: the same note, readable as text."""
    return "\n".join("> " + line if line else ">" for line in match.group(1).splitlines())


def page_markdown(meta: dict[str, str], body: str) -> str:
    parts = [f"# {meta['headline']}", ""]
    if meta.get("abstract"):
        parts += [f"> {meta['abstract']}", ""]
    facts = [meta.get("applies_to", ""), "Last updated " + meta["updated"] if meta.get("updated") else ""]
    if any(facts):
        parts += [" · ".join(f for f in facts if f), ""]
    parts.append(CALLOUT.sub(as_quote, body))
    if meta.get("see_1_label"):
        parts += ["", "## See also", ""]
        n = 1
        while meta.get(f"see_{n}_label"):
            parts.append(f"- [{meta[f'see_{n}_label']}]({meta[f'see_{n}_url']})")
            n += 1
    return "\n".join(parts).rstrip() + "\n"


def main() -> int:
    pages = []
    for path in sorted(CONTENT.rglob("*.md")):
        meta, body = front_matter(path.read_text(encoding="utf-8"))
        url = meta.get("markdown_url")
        if not url:
            continue
        target = OUT / url.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        text = page_markdown(meta, body)
        target.write_text(text, encoding="utf-8")
        pages.append((url, meta, text))

    home, _ = front_matter((CONTENT / "index.md").read_text(encoding="utf-8"))
    # Reading order: follow the pager from the first part of the manual.
    by_page = {url[:-3] + "/": item for item in pages for url in [item[0]]}
    ordered, at = [], "/" + PARTS[0][0] + "/"
    while at in by_page and by_page[at] not in ordered:
        ordered.append(by_page[at])
        at = by_page[at][1].get("next_href", "")
    pages = ordered + [p for p in pages if p not in ordered]
    lines = [f"# {home['name']}", "", f"> {home['site_description']}", ""]
    lines += ["Each link is the Markdown copy of a page of the manual.", ""]
    for section, heading in PARTS:
        lines += [f"## {heading}", ""]
        for url, meta, _ in pages:
            if url.strip("/").split("/")[0].removesuffix(".md") == section:
                lines.append(f"- [{meta['headline']}]({url.lstrip('/')}): {meta['description']}")
        lines.append("")
    lines += ["## Optional", "", "- [Every page in one file](llms-full.txt)", ""]
    (OUT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")
    (OUT / "llms-full.txt").write_text("\n\n".join(text for _, _, text in pages), encoding="utf-8")
    print(f"export_markdown: {len(pages)} page(s), llms.txt and llms-full.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
