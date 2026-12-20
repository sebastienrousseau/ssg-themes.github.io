#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Readability gate: every built page, English and French, reads easily.

Reads the BUILT site in public/ (run `make build` first): every theme page
and the gallery's own, in both languages, skipping redirect stubs. The copy
is the text inside <main>, less code, tables, navigation, forms, footers
and anything hidden from readers (see readability_html.py). Scoring is in
readability_text.py: Flesch Reading Ease for English, Kandel-Moles for
French, with the heuristics and their limits documented there.

Every page gets the structural checks:

  structure  exactly one <main>, holding exactly one <h1>
  lead       the opening paragraph (a <p> of 3+ words, not all links,
             not folded in a closed <details>) follows the h1
             with no heading between, and the words from the h1 to that
             paragraph's end are <= 50
  opener     no sentence or heading starts with throat-clearing
             ("Welcome to", "In today's", "De nos jours", ...)

Pages with at least PROSE_MIN words of prose also get the prose checks:

  ease            reading ease >= 60 (Flesch EN, Kandel-Moles FR)
  avg-sentence    average sentence under 17 words
  long-sentence   no sentence over 25 words
  long-paragraph  no <p> over 4 sentences
  passive         at most 15% of sentences in the passive (an estimate)
  headings        at least one h2/h3 per 300 words

Prose is <p>, <li>, <dd>, <blockquote>, <figcaption> and <summary> text,
plus loose text of 8 words or more; link-only blocks (cards, link lists,
buttons) are navigation and are not scored. Pages marked noindex (the 404s)
are measured and reported but do not fail the gate.

The per-theme summary prints to stdout and the full per-page report is
written to dist/readability.json (READABILITY_REPORT overrides the path).
It is kept out of public/, which is published as is.

Exit 1 when a page of a theme not in READABILITY_PENDING fails.
`python3 scripts/readability.py [theme ...]` limits the run to themes.
"""
from __future__ import annotations

import json
import os
import sys
from collections import Counter
from pathlib import Path

import readability_html as rh
import readability_text as rt

# Every theme is pending its readability rewrite, and so is the gallery.
# The lead removes a theme as its rewrite merges; the set may only shrink
# (tests/unit/test_readability.py), and tests/aaa/content-first.mjs holds
# the same set as CONTENT_PENDING.
READABILITY_PENDING = frozenset({
    "(gallery)", "academic", "accounting", "advisor", "ai", "app", "audio", "banking",
    "blog", "cli", "club", "consulting", "dashboard", "data", "docs", "ecommerce",
    "font", "generator", "ide", "investment", "opensource", "payments", "planner",
    "platform", "portfolio", "product", "research", "saas", "science", "security",
    "specification",
})

GALLERY = {"/": "(gallery)", "/fr/": "(gallery)", "/404.html": "(gallery)", "/fr/404.html": "(gallery)"}
PROSE_MIN = 80
EASE_MIN = 60.0
AVG_SENTENCE_MAX = 17.0
PARAGRAPH_MAX = 4
LEAD_MAX = 50
PASSIVE_MAX = 0.15
WORDS_PER_HEADING = 300
PROSE_KINDS = frozenset({"p", "li", "dd", "blockquote", "figcaption", "summary"})
HEADINGS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6"})
LOOSE_MIN = 8


def _n(text: str) -> int:
    return len(rt.words(text))


def prose_blocks(blocks: list[rh.Block]) -> list[rh.Block]:
    """The blocks a reader reads as running text."""
    return [
        b for b in blocks
        if not b.link_only and (b.kind in PROSE_KINDS or (b.kind == "text" and _n(b.text) >= LOOSE_MIN))
    ]


def lead(blocks: list[rh.Block]) -> tuple[int | None, str | None]:
    """Words from the h1 to the end of the opening paragraph, or why not."""
    start = next((i for i, b in enumerate(blocks) if b.kind == "h1"), None)
    if start is None:
        return None, "no h1 in <main>"
    count = 0
    for block in blocks[start + 1:]:
        if block.kind in HEADINGS:
            return None, f"a {block.kind} ({block.text[:40]!r}) comes before the opening paragraph"
        n = _n(block.text)
        count += n
        if block.kind == "p" and not block.link_only and not block.folded and n >= 3:
            if count > LEAD_MAX:
                return count, f"{count} words from the h1 to the end of the opening paragraph (max {LEAD_MAX})"
            return count, None
    return None, "no opening paragraph after the h1"


def openers(blocks: list[rh.Block], lang: str) -> list[str]:
    """Throat-clearing at the start of a sentence or an h1-h3."""
    found = []
    for block in blocks:
        if block.link_only or block.kind in ("h4", "h5", "h6"):
            continue
        sentences = rt.sentences(block.text, lang)
        if block.kind in HEADINGS:
            sentences = sentences[:1]
        found += [f"{o!r} in {s[:60]!r}" for s in sentences if (o := rt.throat_clearing(s, lang))]
    return found


def long_paragraphs(blocks: list[rh.Block], lang: str) -> list[str]:
    return [
        f"{len(rt.sentences(b.text, lang))} sentences: {b.text[:60]!r}"
        for b in blocks if b.kind == "p" and len(rt.sentences(b.text, lang)) > PARAGRAPH_MAX
    ]


def structure(doc: rh.Document) -> str | None:
    h1s = sum(1 for b in doc.blocks if b.kind == "h1")
    if doc.mains != 1:
        return f"{doc.mains} <main> elements (expected 1)"
    if h1s != 1:
        return f"{h1s} <h1> in <main> (expected 1)"
    return None


def _prose_failures(stats: rt.Stats, paragraphs: list[str], headings: int) -> dict[str, str]:
    failures = {}
    if stats.ease is not None and stats.ease < EASE_MIN:
        failures["ease"] = f"reading ease {stats.ease:.1f} (min {EASE_MIN:.0f})"
    if stats.avg_sentence >= AVG_SENTENCE_MAX:
        failures["avg-sentence"] = f"average sentence {stats.avg_sentence:.1f} words (under {AVG_SENTENCE_MAX:.0f})"
    if stats.long_sentences:
        failures["long-sentence"] = (f"{len(stats.long_sentences)} sentence(s) over {rt.LONG_SENTENCE} words, "
                                     f"longest {stats.max_sentence}: {stats.long_sentences[0][:80]!r}")
    if paragraphs:
        failures["long-paragraph"] = f"{len(paragraphs)} paragraph(s) over {PARAGRAPH_MAX} sentences, first {paragraphs[0]}"
    share = stats.passive / stats.sentences if stats.sentences else 0.0
    if share > PASSIVE_MAX:
        failures["passive"] = f"{stats.passive} of {stats.sentences} sentences passive ({share:.0%}, max {PASSIVE_MAX:.0%})"
    if headings < stats.words // WORDS_PER_HEADING:
        failures["headings"] = f"{headings} h2/h3 for {stats.words} words (one per {WORDS_PER_HEADING})"
    return failures


def analyse(doc: rh.Document) -> dict:
    """Measures and rule failures for one page."""
    blocks = prose_blocks(doc.blocks)
    stats = rt.score([b.text for b in blocks], doc.lang)
    headings = sum(1 for b in doc.blocks if b.kind in ("h2", "h3"))
    lead_words, lead_error = lead(doc.blocks)
    failures: dict[str, str] = {}
    if error := structure(doc):
        failures["structure"] = error
    if lead_error:
        failures["lead"] = lead_error
    if found := openers(doc.blocks, doc.lang):
        failures["opener"] = "; ".join(found[:3])
    prose = stats.words >= PROSE_MIN
    paragraphs = long_paragraphs(blocks, doc.lang)
    if prose:
        failures.update(_prose_failures(stats, paragraphs, headings))
    return {
        "lang": doc.lang, "noindex": doc.noindex, "prose": prose, "words": stats.words,
        "sentences": stats.sentences,
        "ease": round(stats.ease, 1) if stats.ease is not None else None,
        "avg_sentence": round(stats.avg_sentence, 1), "max_sentence": stats.max_sentence,
        "long_sentences": len(stats.long_sentences), "long_paragraphs": len(paragraphs),
        "passive": stats.passive, "headings": headings, "lead_words": lead_words,
        "failures": failures,
    }


def _url(rel: Path) -> str:
    parts = rel.parts
    if parts[-1] == "404.html":
        return "/" + "/".join(parts)
    return "/" + "".join(f"{p}/" for p in parts[:-1])


def walk(public: Path, themes: set[str]):
    """(theme, URL path, file) for every measured page under public/."""
    for path in sorted(public.rglob("*.html")):
        if path.name not in ("index.html", "404.html"):
            continue
        url = _url(path.relative_to(public))
        first = url.split("/")[1]
        theme = first if first in themes else GALLERY.get(url)
        if theme is None:
            continue
        if rh.is_redirect(path.read_text(encoding="utf-8", errors="replace")):
            continue
        yield theme, url, path


def blocking(reports: list[dict], pending=READABILITY_PENDING) -> list[dict]:
    """Failing pages that count: not pending, not noindex."""
    return [r for r in reports if r["failures"] and not r["noindex"] and r["theme"] not in pending]


def summarise(reports: list[dict]) -> dict[str, dict]:
    themes: dict[str, dict] = {}
    for r in reports:
        t = themes.setdefault(r["theme"], {"pages": 0, "prose": 0, "failing": 0, "eases": [], "rules": Counter()})
        t["pages"] += 1
        t["prose"] += r["prose"]
        if r["failures"] and not r["noindex"]:
            t["failing"] += 1
            t["rules"].update(r["failures"].keys())
        if r["prose"] and r["ease"] is not None:
            t["eases"].append((r["ease"], r["path"]))
    return themes


RULES = ("structure", "lead", "opener", "ease", "avg-sentence", "long-sentence", "long-paragraph", "passive", "headings")


def print_table(themes: dict[str, dict], pending) -> None:
    short = ("struct", "lead", "open", "ease", "avg", "longS", "longP", "pass", "head")
    print(f"{'theme':<15}{'pages':>6}{'prose':>6}{'fail':>5}{'avgEase':>8}{'worst':>7}  " + " ".join(f"{s:>6}" for s in short))
    for name, t in sorted(themes.items()):
        eases = [e for e, _ in t["eases"]]
        avg = f"{sum(eases) / len(eases):.1f}" if eases else "-"
        worst = f"{min(eases):.1f}" if eases else "-"
        flag = " (pending)" if name in pending else ""
        counts = " ".join(f"{t['rules'].get(rule, 0):>6}" for rule in RULES)
        print(f"{name:<15}{t['pages']:>6}{t['prose']:>6}{t['failing']:>5}{avg:>8}{worst:>7}  {counts}{flag}")


def run(root: Path, only: list[str]) -> int:
    public = root / "public"
    if not public.is_dir():
        print("readability: public/ is missing; run `make build` first", file=sys.stderr)
        return 2
    themes = {p.name for p in (root / "themes").iterdir() if p.is_dir()}
    reports = []
    for theme, url, path in walk(public, themes):
        if only and theme not in only:
            continue
        report = analyse(rh.read(path.read_text(encoding="utf-8", errors="replace")))
        reports.append({"theme": theme, "path": url, **report})
    out = Path(os.environ.get("READABILITY_REPORT", root / "dist" / "readability.json"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(reports, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print_table(summarise(reports), READABILITY_PENDING)
    failing = blocking(reports)
    for r in failing:
        for rule, detail in r["failures"].items():
            print(f"FAIL {r['theme']}: {r['path']} {rule}: {detail}")
    held = sum(1 for r in reports if r["failures"] and not r["noindex"] and r["theme"] in READABILITY_PENDING)
    print(f"readability: {len(reports)} page(s); {len(failing)} failing" +
          (f"; {held} more in pending themes" if held else "") + f"; report in {out}")
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(run(Path(__file__).resolve().parent.parent, sys.argv[1:]))
