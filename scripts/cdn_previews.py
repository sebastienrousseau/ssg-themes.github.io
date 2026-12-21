#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Serve the gallery's previews and favicon from cloudcdn.pro.

Every image a page loads comes from cloudcdn.pro, never from the site's own
origin (scripts/cloudcdn_images.py fails the build otherwise). The previews
are the one kind of image this repository generates itself: each theme's
social card and registry screenshot (`images/screenshot.png`), the WebP
rungs the gallery cards render (`screenshot.webp`, `tn.webp`, `card.webp`),
the gallery's own social card (`showcase/images/screenshot.png`) and the
favicon. They stay in the repository, where scripts/screenshots.sh writes
them and theme registries read them, but the build no longer publishes
them: this rewrites every reference in `public/` to a CloudCDN URL.

CloudCDN serves images as immutable for a year, so the name carries the
first eight hex digits of the file's SHA-256 (`screenshot.1a2b3c4d.png`).
A new screenshot gets a new URL; until it is published on CloudCDN,
`make check-cloudcdn` names it. `export` copies the current set into a
CloudCDN checkout under `clients/`, skipping files already there.

Usage:  cdn_previews.py rewrite [public]
        cdn_previews.py export <cloudcdn-checkout>
"""

from __future__ import annotations

import hashlib
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CDN_ORIGIN = "https://cloudcdn.pro/"
CDN_BASE = "static-site-generator/v1"
PREVIEWS = ("screenshot.png", "screenshot.webp", "tn.webp", "card.webp")

# A preview reference: an optional origin, `../` or `/`, an optional theme
# directory, then `images/<preview>`. No theme directory means the
# gallery's own card. Photographs (`images/city-640.webp`) never match.
PREVIEW_REF = re.compile(
    r"(?:https?://[a-z0-9.-]+/|(?:\.\./)+|/)?(?:([a-z0-9-]+)/)?images/("
    + "|".join(re.escape(name) for name in PREVIEWS) + r")(?![\w.-])"
)
FAVICON_REF = re.compile(r"(?:https?://[a-z0-9.-]+/|(?:\.\./)+|/)?(?:[a-z0-9-]+/)?favicon\.ico(?![\w.-])")


def source(root: Path, theme: str | None, name: str) -> Path:
    if name == "favicon.ico":
        return root / "favicon.ico"
    if theme is None:
        return root / "showcase" / "images" / name
    return root / "themes" / theme / "images" / name


def cdn_path(root: Path, theme: str | None, name: str) -> str | None:
    """CloudCDN path (without `clients/`) for one preview, or None if absent."""
    path = source(root, theme, name)
    if not path.is_file():
        return None
    digest = hashlib.sha256(path.read_bytes()).hexdigest()[:8]
    folder = "gallery" if theme is None else f"themes/{theme}"
    stem, suffix = name.rsplit(".", 1)
    return f"{CDN_BASE}/{folder}/{stem}.{digest}.{suffix}"


def rewrite(text: str, root: Path = REPO) -> str:
    """Point every preview and favicon reference in `text` at CloudCDN."""
    def preview(match: re.Match[str]) -> str:
        path = cdn_path(root, match.group(1), match.group(2))
        return CDN_ORIGIN + path if path else match.group(0)

    def favicon(match: re.Match[str]) -> str:
        path = cdn_path(root, None, "favicon.ico")
        return CDN_ORIGIN + path if path else match.group(0)

    return FAVICON_REF.sub(favicon, PREVIEW_REF.sub(preview, text))


def rewrite_public(public: Path, root: Path = REPO) -> int:
    changed = 0
    for page in sorted(public.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        new = rewrite(text, root)
        if new != text:
            page.write_text(new, encoding="utf-8")
            changed += 1
    return changed


def every_preview(root: Path) -> list[tuple[str | None, str]]:
    themes = sorted(p.name for p in (root / "themes").iterdir() if p.is_dir())
    items: list[tuple[str | None, str]] = [(t, n) for t in themes for n in PREVIEWS]
    return items + [(None, "screenshot.png"), (None, "favicon.ico")]


def export(root: Path, cdn: Path) -> list[Path]:
    """Copy every preview into a CloudCDN checkout; return the files written."""
    written: list[Path] = []
    for theme, name in every_preview(root):
        path = cdn_path(root, theme, name)
        if path is None:
            continue
        target = cdn / "clients" / path
        if target.is_file():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source(root, theme, name), target)
        written.append(target)
    return written


def main(argv: list[str]) -> int:
    if argv[:1] == ["rewrite"]:
        public = Path(argv[1]) if len(argv) > 1 else REPO / "public"
        print(f"cdn previews: {rewrite_public(public)} page(s) point at cloudcdn.pro")
        return 0
    if argv[:1] == ["export"] and len(argv) == 2:
        for path in export(REPO, Path(argv[1])):
            print(f"  wrote {path}")
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
