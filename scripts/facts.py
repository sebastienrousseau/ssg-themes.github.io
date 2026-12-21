#!/usr/bin/env python3
"""Fill the showcase's headline figures from the gates that produce them.

The page says, above these numbers, that they "are produced by gates that run
on every commit — there are no hardcoded score badges here". That was not
true: all four were typed into public_index.html, and two had gone stale —
it claimed 136 colour pairs when the gate checked 238, and a 6.9 KB heaviest
page when the heaviest was 12.4 KB.

A number typed next to a promise that it is generated is worse than an
ungated number, because the promise is what stops anyone checking. So the
source now carries placeholders and this fills them from the real output. A
placeholder left unfilled fails the build rather than shipping a dash.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys
from html import escape

IMG_TAG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
HAS_ALT = re.compile(r"\salt\s*=", re.IGNORECASE)
SRC = re.compile(r"""\ssrc\s*=\s*["']([^"']*)["']""", re.IGNORECASE)
MISSING_ALT = "<img> missing alt text: "


def bare_images(html: str) -> set[str]:
    """The src of every <img> with no alt attribute ("" for no src)."""
    found = set()
    for tag in IMG_TAG.findall(html):
        if not HAS_ALT.search(tag):
            m = SRC.search(tag)
            found.add(m.group(1) if m else "")
    return found


def confirmed(report: pathlib.Path) -> list[tuple[str, dict]]:
    """The generator's issues with false missing-alt reports removed.

    The generator reports an image with an empty alt, the correct marking for
    a decorative image, as missing alt text. A missing-alt report is kept only
    when the built page has an <img> with that src and no alt attribute.
    """
    data = json.loads(report.read_text(encoding="utf-8"))
    kept = []
    for page in data.get("pages", []):
        path = page.get("path", "")
        built = report.parent / path
        bare = bare_images(built.read_text(encoding="utf-8")) if built.is_file() else None
        for issue in page.get("issues", []):
            message = str(issue.get("message", ""))
            if message.startswith(MISSING_ALT) and bare is not None:
                src = message[len(MISSING_ALT):]
                if (src == "(no src)" and "" not in bare) or (src != "(no src)" and src not in bare):
                    continue
            kept.append((path, issue))
    return kept


def confirmed_issues(report: pathlib.Path) -> int:
    """How many of the report's issues are real."""
    return len(confirmed(report))


def fill_facts(html: str, facts: dict[str, str]) -> str:
    """Write each figure into its `<b data-fact>` placeholder."""
    for key, value in facts.items():
        html = re.sub(
            rf'(<b data-fact="{key}">)[^<]*(</b>)',
            lambda mm, value=value: mm.group(1) + value + mm.group(2),
            html,
        )
    return html


def unfilled(html: str) -> list[str]:
    """Return the placeholders still empty or holding a dash."""
    return re.findall(r'<b data-fact="([a-z]+)">\s*(?:—|-)?\s*</b>', html)


def french(facts: dict[str, str]) -> dict[str, str]:
    """Return the figures in French notation: decimal comma, Ko for KB."""
    return {key: re.sub(r"(\d)\.(\d)", r"\1,\2", value).replace(" KB", "\u00a0Ko")
            for key, value in facts.items()}


def run(script: str) -> str:
    out = subprocess.run(
        [sys.executable, f"scripts/{script}"],
        capture_output=True, text=True, check=False,
    )
    return out.stdout + out.stderr



def stamp_filter_counts(html: str) -> str:
    """Stamp live tile category counts onto .sc-filter-chip buttons before first paint."""
    categories = [
        m.strip()
        for m in re.findall(
            r'<article\b[^>]*\btile-wrapper\b[\s\S]*?<p\b[^>]*\beyebrow\b[^>]*>([^<]+)</p>',
            html,
        )
    ]
    if not categories:
        return html

    def replace_chip(match: re.Match[str]) -> str:
        open_tag, filt, label_text, close_tag = match.groups()
        total = len(categories) if filt == "all" else sum(1 for c in categories if c == filt)
        base = re.sub(r"\s*\(\d+\)$", "", label_text.strip())
        return f"{open_tag}{base} ({total}){close_tag}"

    return re.sub(
        r'(<button\b[^>]*\bclass="[^"]*\bsc-filter-chip\b[^"]*"[^>]*\bdata-filter="([^"]+)"[^>]*>)([^<]*)(</button>)',
        replace_chip,
        html,
    )


def scorecards(root: pathlib.Path, require_complete: bool) -> str:
    rows = []
    for theme in sorted((root / "themes").glob("*/theme.toml")):
        slug = theme.parent.name
        report = root / "public" / slug / "quality-gate-report.json"
        if not report.exists() and not require_complete:
            continue
        result = json.loads(report.read_text(encoding="utf-8"))
        passed = result["passed_pillars"]
        total = result["total_pillars"]
        if require_complete and (passed != 10 or total != 10 or result["total_issues"]):
            failed = [name for name, pillar in result["pillars"].items() if not pillar["pass"]]
            raise ValueError(f"{slug}: {passed}/{total} quality checks passed. " + ", ".join(failed))
        manifest = json.loads((theme.parent / "theme.json").read_text(encoding="utf-8"))
        name = escape(manifest.get("display_name") or manifest["title"])
        rows.append(
            f'<tr><th scope="row"><a href="/{slug}/">{name}</a></th>'
            f'<td>{passed}/{total}</td><td>{result["pages_scanned"]}</td>'
            f'<td><a href="/{slug}/quality-gate-report.json">View {name} report</a></td></tr>'
        )
    print(f"scorecards: {len(rows)} theme reports verified")
    return "".join(rows)


def main() -> int:
    root = pathlib.Path(".")
    page = root / "public" / "index.html"
    if not page.is_file():
        print("facts: public/index.html not built yet", file=sys.stderr)
        return 1

    facts: dict[str, str] = {}

    contrast = run("contrast.py")
    m = re.search(r"all (\d+) token pairs pass", contrast)
    if m:
        facts["tokens"] = m.group(1)

    weight = run("pageweight.py")
    m = re.search(r"at ([\d.]+) KB gzipped", weight)
    if m:
        facts["heaviest"] = f"{m.group(1)} KB"
    m = re.search(r"(\d+) third-party subresources", weight)
    if m:
        facts["thirdparty"] = m.group(1)

    reports = sorted((root / "public").glob("*/accessibility-report.json"))
    if reports:
        total = 0
        for r in reports:
            try:
                total += confirmed_issues(r)
            except (OSError, ValueError):
                print(f"facts: unreadable {r}", file=sys.stderr)
                return 1
        facts["a11y"] = str(total)

    html = fill_facts(page.read_text(encoding="utf-8"), facts)

    try:
        rows = scorecards(root, sys.argv[1:] == ["all"])
    except (OSError, ValueError) as exc:
        print(f"scorecards: {exc}", file=sys.stderr)
        return 1
    html, marker = re.subn(
        r'<tbody data-scorecards(?:="")?>.*?</tbody>',
        lambda _: f'<tbody data-scorecards>{rows}</tbody>',
        html, flags=re.DOTALL,
    )
    if marker != 1:
        print("scorecards: catalogue table not found", file=sys.stderr)
        return 1

    # An unfilled placeholder means a gate changed its wording and this stopped
    # reading it. Better to fail than to publish a dash under a promise.
    fr_page = root / "public" / "fr" / "index.html"
    fr_html = fill_facts(fr_page.read_text(encoding="utf-8"), french(facts)) if fr_page.is_file() else ""
    left = unfilled(html) + [f"{key} (fr)" for key in unfilled(fr_html)]
    if left:
        print(f"facts: no value for {', '.join(left)}", file=sys.stderr)
        return 1

    page.write_text(stamp_filter_counts(html), encoding="utf-8")
    if fr_html:
        fr_page.write_text(stamp_filter_counts(fr_html), encoding="utf-8")
    print("facts: " + ", ".join(f"{k}={v}" for k, v in sorted(facts.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
