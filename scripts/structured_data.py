#!/usr/bin/env python3
"""Verify the AI-discovery surface of the built site.

The showcase's themes claim to be citable by answer engines: JSON-LD on
every page, llms.txt and agents.txt per theme, and article-level schema on
blog posts carrying authorship and a publication date. Before this gate,
none of that was checked — a typo in a template would ship invalid JSON-LD
silently, and the blog themes shipped for a day describing every post as a
generic WebPage with no author or date, which is precisely the metadata an
answer engine needs before it can cite anything.

Rules, applied to public/:
  1. Every <script type="application/ld+json"> block must parse as JSON.
  2. Every page must declare at least one typed entity.
  3. Every page under a /posts/ path must declare a BlogPosting whose
     headline, datePublished and author name are non-empty.
  4. Every theme directory must carry llms.txt and agents.txt.
  5. Every entity uses fields schema.org gives its type, and has what Google
     requires of it (schema_types.py).
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

import schema_types

SCRIPT = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.DOTALL
)


def entities(blob: str) -> list[dict]:
    data = json.loads(blob)
    graph = data.get("@graph", [data])
    return graph if isinstance(graph, list) else [graph]


def post_faults(found: list[dict]) -> list[str]:
    """What a post's BlogPosting lacks. Google's Article rules and ssg's own
    auditor both require an image."""
    posts = [e for e in found if e.get("@type") == "BlogPosting"]
    if not posts:
        return ["post page has no BlogPosting entity"]
    faults = []
    for post in posts:
        image = post.get("image")
        values = {"headline": post.get("headline"), "datePublished": post.get("datePublished"),
                  "author": (post.get("author") or {}).get("name"),
                  "image": image.get("url") if isinstance(image, dict) else image}
        faults += [f"BlogPosting {field} is empty" for field, value in values.items() if not (value or "").strip()]
    return faults


def page_faults(rel: str, blocks: list[str]) -> list[str]:
    faults: list[str] = []
    found: list[dict] = []
    for blob in blocks:
        try:
            found.extend(entities(blob))
        except ValueError as exc:
            faults.append(f"JSON-LD does not parse: {exc}")
    if not any(e.get("@type") for e in found):
        faults.append("JSON-LD carries no typed entity")
    if "/posts/" in f"/{rel}":
        faults += post_faults(found)
    return faults + sorted(set(schema_types.faults(found)))


def redirects(html: str) -> bool:
    """A rename stub only leads to the theme's new name, so it has no data."""
    return 'http-equiv="refresh"' in html


def theme_folders(root: pathlib.Path) -> list[pathlib.Path]:
    """The demos. "404" is the gallery's not-found page and "fr" its French
    home; neither has an llms.txt of its own."""
    return sorted(
        d for d in root.iterdir()
        if (d / "index.html").is_file()
        and not d.name.startswith((".", "_"))
        and d.name not in ("downloads", "assets", "images", "404", "fr")
        and not redirects((d / "index.html").read_text(encoding="utf-8", errors="replace"))
    )


def main() -> int:
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
    errors: list[str] = []
    pages = posts = 0
    for page in sorted(root.rglob("index.html")):
        rel, html = str(page.relative_to(root)), page.read_text(encoding="utf-8", errors="replace")
        blocks = SCRIPT.findall(html)
        # The generator's tags plugin writes the tag pages, not a layout, so a
        # theme cannot put JSON-LD on them.
        if redirects(html) or (not blocks and "/tags/" in f"/{rel}"):
            continue
        if not blocks:
            errors.append(f"{rel}: no JSON-LD")
            continue
        pages += 1
        posts += "/posts/" in f"/{rel}"
        errors += [f"{rel}: {fault}" for fault in page_faults(rel, blocks)]

    themes = theme_folders(root)
    errors += [f"{theme.name}: missing {name}" for theme in themes for name in ("llms.txt", "agents.txt") if not (theme / name).is_file()]
    if errors:
        print(f"structured-data: {len(errors)} failure(s):", file=sys.stderr)
        for error in errors[:20]:
            print(f"  {error}", file=sys.stderr)
        return 1
    print(f"structured-data: {pages} pages carry valid JSON-LD, {posts} posts typed BlogPosting, "
          f"{len(themes)} themes expose llms.txt and agents.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
