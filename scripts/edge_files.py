#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Make public/ ready for Cloudflare Workers static assets.

- Writes `_redirects`: one 301 for every redirect page the build made, so a
  retired address answers with a real redirect. The pages stay, for hosts
  that do not read the file.
- Deletes the gallery's `_headers` (the zone sets the headers, for every
  response) and every `CNAME` (the route in wrangler.jsonc names the host).
- Writes `.assetsignore`, so a theme's own `_headers` and the generator's
  working folders stay in the build and are never uploaded.
- Fails when the site passes a limit of the platform: 2,000 static
  redirects, 20,000 files, 25 MiB a file.

Usage:  edge_files.py <site-url> [public]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REFRESH = re.compile(r'<meta\b[^>]*http-equiv="?refresh"?[^>]*\burl=([^"\'>\s]+)', re.IGNORECASE)
MAX_REDIRECTS, MAX_FILES, MAX_BYTES = 2_000, 20_000, 25 * 1024 * 1024
IGNORED = ("_headers", ".ssg", ".ssg-cache", ".meta", ".ssg-plugin-cache.json", ".DS_Store")


def redirects(public: Path, origin: str) -> list[str]:
    """`/old/ /new/ 301` for every redirect page, in path order."""
    rules = []
    for page in sorted(public.rglob("index.html")):
        found = REFRESH.search(page.read_text(encoding="utf-8")[:4096])
        if found is None:
            continue
        source = "/" + page.parent.relative_to(public).as_posix() + "/"
        target = found.group(1).removeprefix(origin.rstrip("/"))
        if target == source:
            raise ValueError(f"{source} redirects to itself")
        rules.append(f"{source} {target} 301")
    return rules


def over_limits(public: Path, rules: list[str]) -> list[str]:
    files = [path for path in public.rglob("*") if path.is_file()]
    errors = [f"{path.relative_to(public)} is over 25 MiB" for path in files if path.stat().st_size > MAX_BYTES]
    if len(files) > MAX_FILES:
        errors.append(f"{len(files)} files; Workers static assets take {MAX_FILES}")
    if len(rules) > MAX_REDIRECTS:
        errors.append(f"{len(rules)} redirects; `_redirects` takes {MAX_REDIRECTS}")
    return errors


def main(argv: list[str]) -> int:
    public = Path(argv[2]) if len(argv) > 2 else Path("public")
    for path in [public / "_headers", *public.rglob("CNAME")]:
        path.unlink(missing_ok=True)
    (public / ".assetsignore").write_text("\n".join(IGNORED) + "\n", encoding="utf-8")
    rules = redirects(public, argv[1])
    (public / "_redirects").write_text("\n".join(rules) + "\n", encoding="utf-8")
    errors = over_limits(public, rules)
    for error in errors:
        print(f"  FAIL  {error}", file=sys.stderr)
    print(f"edge files: {len(rules)} permanent redirects")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
