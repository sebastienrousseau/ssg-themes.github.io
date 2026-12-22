#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Builds the Docs theme's search index and its agent-facing copies.

Run it after editing any page under `content/`, then commit what it writes:

    python3 themes/docs/tools/build_search.py           # write
    python3 themes/docs/tools/build_search.py --check   # fail if stale

It reads every documentation page in every locale and writes:

* `assets/search-<locale>.json`: the search index. Each page is cut into
  heading sections (`##`, `###` and the `<h2 id>` / `<h3 id>` an endpoint
  uses), and each section carries its plain text and BM25 postings, with
  terms in a heading or page title weighted up. The file also holds the
  stemming rules and stop words, so the browser reduces a query exactly as
  this script reduced the pages; a short synonym vocabulary; and each
  term's nearest neighbours by cosine over positive pointwise mutual
  information vectors learned from these pages (words that keep sharing
  sections end up close). `assets/docs-search.js` loads it on first use.
* `assets/_root/<slug>.md` (and `fr/<slug>.md`): a Markdown copy of every
  page, served next to it for Copy page and View as Markdown.
* `assets/_root/llms.txt` and `llms-full.txt` (https://llmstxt.org/), with
  relative links so they resolve on a site root and under a sub-path alike.
* `related_N_href` / `related_N_label` front matter in each page: the three
  pages whose vocabulary is closest, by TF-IDF cosine.

Standard library only; Python 3.11 or newer.
"""
from __future__ import annotations

import gzip
import json
import math
import re
import sys
import tomllib
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

THEME = Path(__file__).resolve().parent.parent
CONTENT = THEME / "content"
ASSETS = THEME / "assets"
ROOT = ASSETS / "_root"
SKIP_LAYOUTS = {"index", "404"}

# Stemming rules, longest suffix first; the first suffix that leaves at
# least MIN_STEM letters is replaced, then a final "e" is dropped. Light
# on purpose: it only has to make a query and a page agree, and the same
# table runs in the browser.
MIN_STEM = 3
STEM = {
    "en": [
        ["ational", "at"], ["ations", "at"],
        ["ation", "at"], ["ments", ""], ["ment", ""], ["ness", ""], ["ingly", ""],
        ["ings", ""], ["ing", ""], ["ied", "y"], ["ies", "y"], ["edly", ""], ["ed", ""],
        ["ers", ""], ["er", ""], ["ly", ""], ["es", ""], ["s", ""],
    ],
    "fr": [
        ["issements", "ir"], ["issement", "ir"], ["ications", "i"], ["ication", "i"],
        ["ations", "at"], ["ation", "at"], ["ements", "e"], ["ement", "e"],
        ["euses", ""], ["euse", ""], ["eurs", ""], ["eur", ""], ["iques", ""], ["ique", ""],
        ["ables", ""], ["able", ""], ["ees", ""], ["ee", ""], ["er", ""], ["ez", ""],
        ["es", ""], ["s", ""],
    ],
}
STOP = {
    "en": """a about after again all also an and any are as at be because been before
being both but by can could did do does doing done each either every for from had
has have having here how i if in into is it its just me more most my no nor not of
on once only or other our out over own same should so some such than that the their
them then there these they this those through to too under until up very was we
were what when where which while who whom why will with would you your yours""".split(),
    "fr": """a afin ai aie au aux avec avez avoir ce ceci cela celle celui ces cet cette
comme comment dans de des donc dont du elle en est et etre eux il ils je la le les
leur leurs lui ma mais me meme mes moi mon ne ni nos notre nous on ou par pas peut
plus pour qu que quel quelle quelles quels qui sa sans se ses si son sont sur ta te
tes toi ton tous tout tu un une vos votre vous y faire fait faut quoi""".split(),
}
# Small developer vocabulary, applied to the stems both ways.
SYNONYMS = {
    "en": [
        ["auth", "authentication", "authenticate", "key", "token", "bearer", "credential"],
        ["install", "setup", "add", "download"],
        ["error", "fault", "failure", "exception", "fail"],
        ["config", "configure", "configuration", "setting", "option"],
        ["rotate", "renew", "replace", "revoke"],
        ["delete", "remove"],
        ["publish", "create", "upload", "put"],
        ["search", "find", "query", "look"],
        ["language", "locale", "translation", "translate", "i18n"],
        ["colour", "color", "palette", "token"],
        ["sdk", "library", "client", "package"],
        ["app", "application", "desktop", "cli"],
        ["limit", "throttle", "quota", "429"],
        ["changelog", "release", "version", "changes"],
        ["endpoint", "route", "path", "api"],
        ["offline", "sync"],
        ["shortcut", "keyboard", "key"],
        ["ai", "answer", "ask", "assistant", "llm"],
        ["markdown", "md", "copy"],
    ],
    "fr": [
        ["auth", "authentification", "authentifier", "cle", "jeton", "bearer"],
        ["installer", "installation", "mise", "place", "ajouter", "telecharger"],
        ["erreur", "echec", "exception", "panne"],
        ["configurer", "configuration", "reglage", "option", "parametre"],
        ["renouveler", "renouvellement", "remplacer", "revoquer"],
        ["supprimer", "suppression", "retirer"],
        ["publier", "creer", "envoyer", "put"],
        ["chercher", "recherche", "trouver", "requete"],
        ["langue", "locale", "traduction", "traduire"],
        ["couleur", "palette", "jeton"],
        ["sdk", "bibliotheque", "client", "paquet"],
        ["application", "app", "bureau", "cli"],
        ["limite", "debit", "quota", "429"],
        ["version", "notes", "historique"],
        ["point", "terminaison", "endpoint", "api", "chemin"],
        ["hors", "ligne", "sync"],
        ["raccourci", "clavier", "touche"],
        ["ia", "reponse", "demander", "assistant", "llm"],
        ["markdown", "md", "copier"],
    ],
}
HEADING_WEIGHT = 3.0
TITLE_WEIGHT = 1.5
# Words inside code blocks still match (a command, a header name) but count
# for less than prose, so a sample request does not outrank the guide.
CODE_WEIGHT = 0.3
NEIGHBOURS = 2
NEIGHBOUR_MIN = 0.4


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def stem(word: str, lang: str) -> str:
    for suffix, repl in STEM[lang]:
        if word.endswith(suffix) and len(word) - len(suffix) + len(repl) >= MIN_STEM:
            word = word[: len(word) - len(suffix)] + repl
            break
    if len(word) > MIN_STEM + 1 and word.endswith("e"):
        word = word[:-1]
    return word


def terms(text: str, lang: str) -> list[str]:
    stop = set(STOP[lang])
    return [stem(w, lang) for w in re.findall(r"[a-z0-9]+", fold(text))
            if w not in stop and (len(w) > 1 or w.isdigit())]


def front_matter(path: Path) -> tuple[dict[str, str], str, str]:
    text = path.read_text(encoding="utf-8")
    _, head, body = text.split("---\n", 2)
    meta = {}
    for line in head.splitlines():
        key, _, value = line.partition(": ")
        if value:
            meta[key.strip()] = json.loads(value)
    return meta, head, body


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", fold(text)).strip("-")


HEAD_RE = re.compile(r'^(#{2,3}) (.+)$|^<h([23]) id="([^"]+)"[^>]*>(.*?)</h[23]>', re.M)
FENCE_RE = re.compile(r"^```[^\n]*\n(.*?)^```", re.M | re.S)


def plain(md: str) -> str:
    """Prose without code blocks or markup, one line per paragraph."""
    md = FENCE_RE.sub("\n", md)
    md = re.sub(r'<p class="(?:tab-label|code-cap)">.*?</p>', "", md)
    md = re.sub(r"<dt>(.*?)</dt><dd>(.*?)</dd>", r"\1: \2. ", md)
    md = re.sub(r"<[^>]+>", " ", md)
    md = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"[*`]", "", md)
    rows = []
    for line in md.splitlines():
        line = line.strip()
        if re.fullmatch(r"\|[\s|:-]+\|", line):
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            line = ": ".join(c for c in cells if c) + "."
        line = re.sub(r"^(?:[-*]|\d+\.)\s+", "", line)
        rows.append(line)
    text = "\n".join(rows)
    text = re.sub(r"\n{2,}", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s+([.,:;])", r"\1", text)
    text = re.sub(r"\.\.", ".", text)
    return text.strip()


def sections(meta: dict, body: str) -> list[dict]:
    out = [{"a": "", "t": meta["headline"], "md": meta.get("lead", "") + "\n\n"}]
    pos = 0
    for m in HEAD_RE.finditer(body):
        out[-1]["md"] += body[pos:m.start()]
        if m.group(1):
            title, anchor = m.group(2).strip(), slugify(m.group(2))
        else:
            title, anchor = re.sub(r"<[^>]+>", "", m.group(5)), m.group(4)
        out.append({"a": anchor, "t": title, "md": ""})
        pos = m.end()
    out[-1]["md"] += body[pos:]
    return out


def markdown_copy(meta: dict, body: str) -> str:
    md = body
    md = re.sub(r'<h([23]) id="[^"]+"[^>]*>(.*?)</h[23]>', lambda m: "#" * int(m.group(1)) + " " + m.group(2), md)
    # The shared FAQ: each question becomes a level-3 heading, as it was
    # written before the page moved to <details>.
    md = re.sub(r'<details class="faq-item"><summary>(.*?)</summary><div class="faq-answer">(.*?)</div></details>', r"### \1\n\n\2\n", md)
    md = re.sub(r'<p class="(?:tab-label|code-cap)">(.*?)</p>', r"**\1**", md)
    md = re.sub(r'<p class="endpoint-line">(.*?)</p>', r"\1", md)
    md = re.sub(r'<strong class="callout-h">(.*?)</strong>\s*', r"**\1:** ", md)
    md = re.sub(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", r"- \1: \2", md)
    md = re.sub(r'<li><a href="([^"]+)">(.*?)</a></li>', r"- [\2](\1)", md)
    md = re.sub(r'<span class="method[^"]*">(.*?)</span>', r"\1", md)
    md = re.sub(r'<span class="param-(?:type|req)">(.*?)</span>', r"(\1)", md)
    md = re.sub(r"<code>(.*?)</code>", r"`\1`", md)
    md = re.sub(r"<strong>(.*?)</strong>", r"**\1**", md)
    md = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", md)
    md = re.sub(r"</?(?:div|section|ul|dl|p)\b[^>]*>", "", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    return f"# {meta['headline']}\n\n> {meta.get('lead', '')}\n\n{md}\n"


def pages_of(locale: str, default: str) -> list[tuple[Path, dict, str, str]]:
    base = CONTENT if locale == default else CONTENT / locale
    found = []
    for path in sorted(base.glob("*.md")):
        meta, head, body = front_matter(path)
        if meta.get("layout") in SKIP_LAYOUTS:
            continue
        found.append((path, meta, head, body))
    order = {k: i for i, k in enumerate(
        ["install", "quickstart", "config", "auth", "search", "a11y", "api", "sdks",
         "apps", "reference", "changelog"])}
    found.sort(key=lambda p: order.get(p[1].get("translation_key"), 99))
    return found


def neighbours(sec_terms: list[Counter]) -> dict[str, list[str]]:
    """Nearest terms by cosine over PPMI vectors built from section co-occurrence."""
    df = Counter()
    for c in sec_terms:
        df.update(c.keys())
    vocab = [t for t, n in df.items() if n >= 2 and not t.isdigit()]
    keep = set(vocab)
    co: dict[str, Counter] = defaultdict(Counter)
    for c in sec_terms:
        ts = [t for t in c if t in keep]
        for t in ts:
            for u in ts:
                if u != t:
                    co[t][u] += 1
    total = len(sec_terms)
    vec: dict[str, dict[str, float]] = {}
    for t in vocab:
        row = {}
        for u, n in co[t].items():
            pmi = math.log(n * total / (df[t] * df[u]))
            if pmi > 0:
                row[u] = pmi
        norm = math.sqrt(sum(v * v for v in row.values())) or 1.0
        vec[t] = {u: v / norm for u, v in row.items()}
    near = {}
    for t in sorted(vocab):
        scored = []
        for u, together in co[t].items():
            if u not in vec or u == t or together < 2:
                continue
            a, b = vec[t], vec[u]
            if len(a) > len(b):
                a, b = b, a
            cos = sum(v * b.get(k, 0.0) for k, v in a.items())
            if cos >= NEIGHBOUR_MIN:
                scored.append((-cos, u))
        scored.sort()
        if scored:
            near[t] = [u for _, u in scored[:NEIGHBOURS]]
    return near


def synonyms(lang: str, vocab: set[str]) -> dict[str, list[str]]:
    out: dict[str, set[str]] = defaultdict(set)
    for group in SYNONYMS[lang]:
        stems = sorted({stem(fold(w), lang) for w in group})
        for s in stems:
            out[s].update(x for x in stems if x != s and x in vocab)
    return {k: sorted(v) for k, v in sorted(out.items()) if v}


def build_locale(locale: str, default: str, prefix: str):
    pages = pages_of(locale, default)
    idx_pages, secs, sec_terms, page_vecs = [], [], [], []
    for pi, (path, meta, _head, body) in enumerate(pages):
        url = f"{meta['locale_path']}{path.stem}/"
        idx_pages.append({"u": url, "t": meta["headline"], "g": meta.get("group_label", "")})
        title_terms = terms(meta["headline"], locale)
        page_counter = Counter()
        for sec in sections(meta, body):
            text = plain(sec["md"])
            code = " ".join(FENCE_RE.findall(sec["md"]))
            c = Counter()
            for t in terms(text, locale):
                c[t] += 1.0
            for t in terms(code, locale):
                c[t] += CODE_WEIGHT
            for t in terms(sec["t"], locale):
                c[t] += HEADING_WEIGHT
            for t in title_terms:
                c[t] += TITLE_WEIGHT
            if not text and not c:
                continue
            secs.append({"p": pi, "a": sec["a"], "t": sec["t"], "x": text, "l": round(sum(c.values()), 2)})
            sec_terms.append(c)
            page_counter.update(terms(text, locale))
        page_vecs.append(page_counter)

    post: dict[str, list] = defaultdict(list)
    for i, c in enumerate(sec_terms):
        for t, w in sorted(c.items()):
            post[t] += [i, round(w, 2)]
    vocab = set(post)
    index = {
        "v": 1, "lang": locale, "min": MIN_STEM, "stem": STEM[locale], "stop": STOP[locale],
        "pages": idx_pages, "s": secs,
        "avg": round(sum(s["l"] for s in secs) / max(len(secs), 1), 3),
        "post": dict(sorted(post.items())),
        "syn": synonyms(locale, vocab),
        "near": neighbours(sec_terms),
    }

    # Related pages by TF-IDF cosine over page bodies.
    n = len(page_vecs)
    pdf = Counter()
    for c in page_vecs:
        pdf.update(c.keys())
    tfidf = []
    for c in page_vecs:
        v = {t: (1 + math.log(k)) * math.log(n / pdf[t]) for t, k in c.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        tfidf.append({t: x / norm for t, x in v.items()})
    related = []
    for i in range(n):
        scores = sorted(
            ((-sum(w * tfidf[j].get(t, 0.0) for t, w in tfidf[i].items()), j) for j in range(n) if j != i))
        related.append([j for _, j in scores[:3]])

    files: dict[Path, str] = {}
    files[ASSETS / f"search-{locale}.json"] = json.dumps(index, ensure_ascii=False, separators=(",", ":"))
    for i, (path, meta, head, body) in enumerate(pages):
        files[ROOT / prefix / f"{path.stem}.md"] = markdown_copy(meta, body)
        lines = [l for l in head.splitlines() if not l.startswith("related_")]
        for k, j in enumerate(related[i], 1):
            target = pages[j]
            lines.append(f'related_{k}_href: {json.dumps(idx_pages[j]["u"], ensure_ascii=False)}')
            lines.append(f'related_{k}_label: {json.dumps(target[1].get("crumb", target[1]["headline"]), ensure_ascii=False)}')
        files[path] = "---\n" + "\n".join(lines) + "\n---\n" + body
    return pages, files


def llms(pages, site: dict) -> tuple[str, str]:
    groups: dict[str, list] = {}
    for path, meta, _h, _b in pages:
        groups.setdefault(meta.get("group_label", "Pages"), []).append((path, meta))
    intro = (
        "Docs is the sample brand of an SSG documentation theme. The pages under API reference, "
        "SDKs and libraries and Apps document a fictional product; the other pages describe the real "
        "theme. Every link below is a plain Markdown copy of the page."
    )
    out = [f"# {site['site_name']}", "", f"> {site['site_description']}", "", intro, ""]
    for g, items in groups.items():
        out.append(f"## {g}")
        out.append("")
        for path, meta in items:
            out.append(f"- [{meta['headline']}]({path.stem}.md): {meta.get('lead', '')}")
        out.append("")
    out += ["## Optional", "", "- [llms-full.txt](llms-full.txt): every page above in reading order, in one file",
            "- [Documentation en français](fr/installation.md): the same pages in French, under fr/", ""]
    full = [f"# {site['site_name']}", "", f"> {site['site_description']}", ""]
    for path, meta, _h, body in pages:
        full.append(markdown_copy(meta, body))
    return "\n".join(out), "\n".join(full)


def main() -> int:
    check = "--check" in sys.argv
    cfg = tomllib.loads((THEME / "ssg.toml").read_text(encoding="utf-8"))
    i18n = cfg.get("i18n", {})
    default = i18n.get("default_locale", "en")
    files: dict[Path, str] = {}
    default_pages = []
    for locale in i18n.get("locales", [default]):
        prefix = "" if locale == default else locale
        pages, out = build_locale(locale, default, prefix)
        files.update(out)
        if locale == default:
            default_pages = pages
    full_index, full_text = llms(default_pages, cfg)
    files[ROOT / "llms.txt"] = full_index
    files[ROOT / "llms-full.txt"] = full_text

    stale = []
    for path, text in files.items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current != text:
            stale.append(path)
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
    for path in sorted(p for p in files if p.suffix == ".json"):
        raw = files[path].encode()
        print(f"{path.relative_to(THEME)}: {len(raw) / 1024:.1f} KB, "
              f"{len(gzip.compress(raw, 9)) / 1024:.1f} KB gzipped")
    if check and stale:
        for path in stale:
            print(f"stale: {path.relative_to(THEME)}", file=sys.stderr)
        print("Run python3 themes/docs/tools/build_search.py and commit the result.", file=sys.stderr)
        return 1
    print(f"{len(files)} file(s) {'checked' if check else 'written'}, {len(stale)} changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
