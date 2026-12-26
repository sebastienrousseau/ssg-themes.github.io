#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Encode the pictures of each theme's gallery page, and read its colours.

tests/aaa/elements.mjs captures the pictures from the built site as PNG.
This turns them into WebP rungs inside a CloudCDN checkout, under names
that carry the first eight hex digits of each file's SHA-256, and records
the names in showcase/shots.json, which is all the build needs: the
pictures themselves never enter this repository.

The colours come from the same captures, as area painted on the home page.

Usage:  theme_shots.py encode <captures> <cloudcdn-checkout>
        theme_shots.py check      shots.json still matches every theme.json
"""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CDN_BASE = "static-site-generator/v1/themes"
# picture -> (widths, height / width)
RUNGS = {"screen": ((800, 1440, 2400), 900 / 1440), "phone": ((390, 780), 844 / 390), "element": ((600, 1200), 3 / 4)}
QUALITY = "80"
# The three dots of a drawn window are a picture of macOS, not a palette.
WINDOW_DOTS = frozenset({"#ff5f57", "#ff5f56", "#febc2e", "#ffbd2e", "#28c840", "#27c93f"})


def kind(name: str) -> str:
    """The rung set a picture uses: `screen-dark` and `element-3` share theirs."""
    return name.split("-", 1)[0]


# --- colours -----------------------------------------------------------------

def oklab(colour: str) -> tuple[float, float, float]:
    channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)
    long = math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    medium = math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    short = math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    return (0.2104542553 * long + 0.7936177850 * medium - 0.0040720468 * short,
            1.9779984951 * long - 2.4285922050 * medium + 0.4505937099 * short,
            0.0259040371 * long + 0.7827717662 * medium - 0.8086757660 * short)


def chroma(colour: str) -> float:
    return math.hypot(*oklab(colour)[1:])


HUES = ((20, "pink"), (37, "red"), (75, "orange"), (112, "yellow"), (160, "green"), (215, "teal"), (278, "blue"), (322, "purple"), (361, "pink"))


def neutral(light: float, strength: float, hue: float) -> str:
    """The name of a colour too weak to have a hue, or ""."""
    if light < 0.24:
        return "black"
    if strength >= 0.035:
        return ""
    if light < 0.93:
        return "grey"
    return "cream" if strength > 0.006 and 40 < hue < 120 else "white"


def family(colour: str) -> str:
    """The plain name a person would search for."""
    light, a, b = oklab(colour)
    strength, hue = math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360
    plain = neutral(light, strength, hue)
    if plain:
        return plain
    if hue < HUES[0][0] and light < 0.4:
        return "red"
    name = next(name for limit, name in HUES if hue < limit)
    if name not in ("orange", "yellow"):
        return name
    if light > 0.85 and strength < 0.09:
        return "cream"
    return "brown" if light < 0.55 else name


def shade(colour: str) -> str:
    """"dark" or "light" for a named hue well away from its middle."""
    if family(colour) in ("black", "white", "grey", "cream", "brown"):
        return ""
    light = oklab(colour)[0]
    return "dark" if light < 0.42 else "light" if light > 0.76 else ""


def ranked(area: dict[str, float]) -> list[tuple[str, float]]:
    """Colours in the order to pick them, each with how far it must be from
    those already picked: the vivid by area and strength, then any by area."""
    vivid = sorted((c for c in area if chroma(c) > 0.06), key=lambda c: (-area[c] ** 0.5 * chroma(c), c))
    return [(c, 0.12) for c in vivid] + [(c, 0.05) for c in sorted(area, key=lambda c: (-area[c], c))]


def choose(palette: dict, count: int = 5) -> list[str]:
    """The page's ground and its text, then its strongest colours by area."""
    grounds, inks = dict(palette["grounds"]), dict(palette["inks"])
    ground = max(grounds, key=grounds.get)
    contrasting = [c for c in inks if math.dist(oklab(c), oklab(ground)) > 0.4]
    picked = [ground, max(contrasting or inks, key=inks.get)]
    area = {c: grounds.get(c, 0) + inks.get(c, 0) for c in {**grounds, **inks} if c not in WINDOW_DOTS}
    for colour, apart in ranked(area):
        if len(picked) < count and all(math.dist(oklab(colour), oklab(p)) > apart for p in picked):
            picked.append(colour)
    return picked


# --- pictures ----------------------------------------------------------------

def encode(source: Path, width: int, folder: Path) -> str:
    """Write one WebP rung under its content hash; return the hash."""
    with tempfile.TemporaryDirectory() as tmp:
        draft = Path(tmp) / "draft.webp"
        subprocess.run(["magick", str(source), "-strip", "-filter", "Lanczos", "-resize", f"{width}x", "-quality", QUALITY,
                        "-define", "webp:method=6", "-define", "webp:use-sharp-yuv=true", str(draft)], check=True)
        data = draft.read_bytes()
    digest = hashlib.sha256(data).hexdigest()[:8]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{source.stem}-{width}.{digest}.webp").write_bytes(data)
    return digest


def encode_all(captures: Path, cdn: Path) -> dict:
    jobs, manifest = [], {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        for folder in sorted(p for p in captures.iterdir() if p.is_dir()):
            theme = json.loads((REPO / "themes" / folder.name / "theme.json").read_text(encoding="utf-8"))
            palette = json.loads((folder / "palette.json").read_text(encoding="utf-8"))
            entry = manifest[folder.name] = {"colours": choose(palette), "elements": subjects(theme), "pictures": {}}
            target = cdn / "clients" / CDN_BASE / folder.name
            for picture in sorted(folder.glob("*.png")):
                for width in RUNGS[kind(picture.stem)][0]:
                    jobs.append((entry, picture.stem, width, pool.submit(encode, picture, width, target)))
        for entry, name, width, job in jobs:
            entry["pictures"].setdefault(name, {})[str(width)] = job.result()
    return manifest


def url(theme: str, name: str, width: int | str, digest: str) -> str:
    return f"https://cloudcdn.pro/{CDN_BASE}/{theme}/{name}-{width}.{digest}.webp"


def load(root: Path = REPO) -> dict:
    return json.loads((root / "showcase" / "shots.json").read_text(encoding="utf-8"))


# --- the check ---------------------------------------------------------------

def subjects(theme: dict) -> list[str]:
    """What each element picture shows: its page and heading."""
    return [f"{e['page']}#{e.get('heading', '')}" for e in theme.get("elements", [])]


def check(root: Path = REPO) -> list[str]:
    shots, errors = load(root), []
    for manifest in sorted((root / "themes").glob("*/theme.json")):
        slug, theme = manifest.parent.name, json.loads(manifest.read_text(encoding="utf-8"))
        entry = shots.get(slug)
        if entry is None:
            errors.append(f"{slug}: showcase/shots.json has no pictures of it")
            continue
        if entry["elements"] != subjects(theme):
            errors.append(f"{slug}: its elements changed since they were photographed")
        wanted = {"screen", "screen-dark", "phone", "phone-dark"} | {f"element-{i + 1}" for i in range(len(subjects(theme)))}
        if set(entry["pictures"]) != wanted:
            errors.append(f"{slug}: pictures are {sorted(entry['pictures'])}, not {sorted(wanted)}")
    return errors


def main(argv: list[str]) -> int:
    if argv[:1] == ["encode"] and len(argv) == 3:
        manifest = {**(load() if (REPO / "showcase/shots.json").is_file() else {}), **encode_all(Path(argv[1]), Path(argv[2]))}
        text = json.dumps(dict(sorted(manifest.items())), ensure_ascii=False, indent=1)
        (REPO / "showcase" / "shots.json").write_text(text + "\n", encoding="utf-8")
        print(f"theme shots: {len(manifest)} themes in showcase/shots.json")
        return 0
    if argv == ["check"]:
        errors = check()
        for error in errors:
            print(f"  FAIL  {error}; run `make theme-shots`")
        print(f"theme shots: {len(errors)} stale")
        return 1 if errors else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
