#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Search-engine audit of the built gallery, over one domain.

Every theme is served from themes.static-site-generator.com, so Google,
Bing and Ahrefs judge them as one site: a title, description or page body
repeated across two themes is a duplicate, whichever theme it is in.

Rules and where they come from:
  E (error, fails the gate)  W (warning, fails the gate)  I (information)
  title: one, unique, 30 to 60 characters (Bing, Ahrefs)
  description: one, unique, 110 to 160 characters (WEBSITE-STANDARD.md 4)
  one non-empty h1, at most 70 characters; no skipped heading level
  canonical: one, absolute, naming the page itself or a built page
  hreflang: self-reference, x-default, every alternate a canonical URL
  and reciprocal (Google)
  og:title, og:description, og:image, og:url (= canonical), og:type and
  twitter:card present; og:description equal to the meta description
  img alt present, width and height set (Google, CLS)
  no http:, javascript: or vague ("click here", "learn more") links
  JSON-LD parses; html lang and viewport present
  every indexable page in a sitemap reachable from /robots.txt, and
  every sitemap URL an indexable canonical page (Google, Bing)
  body text of two pages at most 60% alike (5-word shingles)

Usage: seo_audit.py public [theme ...]   (no theme: every page)
"""
import json
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path

ORIGIN = "https://themes.static-site-generator.com"
VAGUE = {"click here", "here", "read more", "more", "learn more", "this", "link", "en savoir plus", "ici", "cliquez ici", "lire la suite", "plus"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.titles, self.descs, self.robots, self.canon = [], [], [], []
        self.hreflang, self.meta, self.h, self.imgs, self.links = [], {}, [], [], []
        self.jsonld, self.viewport = [], False
        self._stack, self._cap, self._buf = [], None, []
        self._skip = 0
        self.text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            n = (a.get("name") or a.get("property") or "").lower()
            c = a.get("content", "")
            if n == "description":
                self.descs.append(c)
            elif n == "robots":
                self.robots.append(c.lower())
            elif n == "viewport":
                self.viewport = True
            elif n.startswith(("og:", "twitter:")):
                self.meta.setdefault(n, c)
        elif tag == "link":
            rel = (a.get("rel") or "").lower().split()
            if "canonical" in rel:
                self.canon.append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a.get("href", "")))
        elif tag == "img":
            self.imgs.append(a)
        if tag in ("title", "h1", "h2", "h3", "h4", "h5", "h6", "a") or (tag == "script" and a.get("type") == "application/ld+json"):
            self._stack.append((tag, a, len(self._buf)))
        if tag in ("script", "style", "nav", "header", "footer", "noscript", "template", "svg"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "header", "footer", "noscript", "template", "svg") and self._skip:
            self._skip -= 1
        for i in range(len(self._stack) - 1, -1, -1):
            t, a, start = self._stack[i]
            if t == tag:
                txt = re.sub(r"\s+", " ", "".join(self._buf[start:])).strip()
                del self._stack[i]
                if t == "title":
                    self.titles.append(txt)
                elif t[0] == "h" and t[1:].isdigit():
                    self.h.append((int(t[1]), txt))
                elif t == "a":
                    self.links.append((a.get("href"), txt or a.get("aria-label", ""), a))
                elif t == "script":
                    self.jsonld.append("".join(self._buf[start:]))
                break

    def handle_data(self, data):
        self._buf.append(data)
        if not self._skip:
            self.text.append(data)


def url_of(p, root):
    rel = p.relative_to(root).as_posix()
    rel = rel.removesuffix("index.html")
    return f"{ORIGIN}/{rel}"


def audit(root):
    pages = {}
    for f in sorted(root.rglob("*.html")):
        rel = f.relative_to(root).as_posix()
        if "/404" in "/" + rel or rel.startswith(("_", "debug")):
            continue
        p = Page()
        try:
            p.feed(f.read_text(errors="replace"))
        except Exception as e:  # noqa: BLE001
            print(f"parse {rel}: {e}", file=sys.stderr)
            continue
        pages[url_of(f, root)] = p
    findings = defaultdict(list)
    idx = {}
    for u, p in pages.items():
        add = findings[u].append
        noindex = any("noindex" in r for r in p.robots)
        if p.canon and p.canon[0] != u:
            if p.canon[0] in pages or p.canon[0].rstrip("/") + "/" in pages:
                continue  # alias page that points at its canonical
            add(("E", "canonical-not-self-or-missing-target", p.canon[0]))
            continue
        if noindex:
            continue
        idx[u] = p
        if not p.lang:
            add(("E", "html-lang-missing", ""))
        if not p.viewport:
            add(("E", "viewport-missing", ""))
        if len(p.titles) != 1:
            add(("E", "title-count", len(p.titles)))
        t = p.titles[0] if p.titles else ""
        if t and not 30 <= len(t) <= 60:
            add(("W", "title-length", f"{len(t)}: {t}"))
        if len(p.descs) != 1:
            add(("E", "description-count", len(p.descs)))
        d = p.descs[0] if p.descs else ""
        if d and not 110 <= len(d) <= 160:
            add(("W" if 50 <= len(d) <= 170 else "E", "description-length", f"{len(d)}: {d}"))
        if not p.canon:
            add(("E", "canonical-missing", ""))
        elif len(p.canon) > 1:
            add(("E", "canonical-multiple", p.canon))
        h1 = [x for lv, x in p.h if lv == 1]
        if len(h1) != 1:
            add(("E", "h1-count", h1))
        elif len(h1[0]) > 70 or not h1[0]:
            add(("W", "h1-length", h1[0]))
        prev = 0
        for lv, x in p.h:
            if prev and lv > prev + 1:
                add(("W", "heading-skip", f"h{prev}->h{lv} {x[:50]}"))
            prev = lv
        for k in ("og:title", "og:description", "og:image", "og:url", "og:type", "twitter:card", "twitter:title", "twitter:description", "twitter:image"):
            if not p.meta.get(k):
                add(("E", "og-missing", k))
        if p.meta.get("og:url") and p.canon and p.meta["og:url"] != p.canon[0]:
            add(("E", "og-url-not-canonical", p.meta["og:url"]))
        od = p.meta.get("og:description", "")
        if od and od != d:
            add(("W", "og-description-differs", od))
        if od and not re.search(r"[.!?…»)\"”]$", od.strip()):
            add(("W", "og-description-truncated", od))
        if p.meta.get("og:type") == "article" and u.rstrip("/").count("/") <= 3:
            add(("W", "og-type-article-on-home", u))
        if t and p.meta.get("og:title") and p.meta["og:title"] != t:
            add(("I", "og-title-differs", p.meta["og:title"]))
        langs = dict(p.hreflang)
        theme = u[len(ORIGIN) + 1:].split("/")[0]
        home = u.rstrip("/") == f"{ORIGIN}/{theme}".rstrip("/")
        # A French edition is more than a /fr/ home page: a theme with one
        # stub page per language (payments) has no edition to point at.
        fr = f"{ORIGIN}/{theme}/fr/".replace("//fr", "/fr")
        if home and not p.hreflang and sum(x.startswith(fr) for x in pages) > 1:
            add(("E", "hreflang-missing", ""))
        if p.hreflang:
            if "x-default" not in langs:
                add(("E", "hreflang-no-x-default", ""))
            if not any(h == u for _, h in p.hreflang):
                add(("E", "hreflang-no-self", [h for _, h in p.hreflang]))
            for lg, h in p.hreflang:
                tgt = pages.get(h)
                if h not in pages:
                    add(("E", "hreflang-to-non-canonical", f"{lg} {h}"))
                elif tgt and lg != "x-default" and not any(hh == u for _, hh in tgt.hreflang):
                    add(("E", "hreflang-not-reciprocal", f"{lg} {h}"))
        for img in p.imgs:
            if img.get("alt") is None:
                add(("E", "img-alt-missing", img.get("src")))
            if not (img.get("width") and img.get("height")):
                add(("W", "img-no-dimensions", img.get("src")))
        for href, txt, a in p.links:
            if href is None:
                continue
            if txt.strip().lower().strip(".:→ ") in VAGUE:
                add(("W", "vague-link-text", f"{txt} -> {href}"))
            if href.startswith("http://"):
                add(("E", "http-link", href))
            if href.startswith("javascript:"):
                add(("E", "js-link", href))
            if href.startswith(("/", ORIGIN + "/")) and re.search(r"/index\.html(?:[#?]|$)", href):
                add(("W", "link-to-index-html", href))
        for j in p.jsonld:
            try:
                json.loads(j)
            except ValueError:
                add(("E", "jsonld-invalid", j[:80]))
        words = len(re.findall(r"\w+", " ".join(p.text)))
        p.words = words
        if words < 250:
            add(("I", "low-word-count", words))
    # cross-site duplicates (one domain: Google/Ahrefs see every theme together)
    for key, get in (("title", lambda p: p.titles[0] if p.titles else ""),
                     ("description", lambda p: p.descs[0] if p.descs else ""),
                     ("h1", lambda p: next((x for lv, x in p.h if lv == 1), ""))):
        seen = defaultdict(list)
        for u, p in idx.items():
            v = get(p).strip().lower()
            if v:
                seen[v].append(u)
        for v, us in seen.items():
            if len(us) > 1:
                for u in us:
                    findings[u].append(("E" if key != "h1" else "W", f"duplicate-{key}", f"{v[:70]} x{len(us)}: {[x for x in us if x != u][:3]}"))
    # near-duplicate body text (shingles)
    sh = {}
    for u, p in idx.items():
        w = re.findall(r"\w+", " ".join(p.text).lower())
        sh[u] = {" ".join(w[i:i + 5]) for i in range(max(0, len(w) - 4))}
    us = [u for u in sh if len(sh[u]) > 40]
    for i, a in enumerate(us):
        for b in us[i + 1:]:
            A, B = sh[a], sh[b]
            j = len(A & B) / len(A | B)
            if j >= 0.6:
                findings[a].append(("W", "near-duplicate-content", f"{j:.2f} {b}"))
                findings[b].append(("W", "near-duplicate-content", f"{j:.2f} {a}"))
    # sitemap coverage: only the sitemaps a crawler reaches from /robots.txt
    sm, todo, seen = set(), re.findall(r"Sitemap:\s*(\S+)", (root / "robots.txt").read_text()), set()
    while todo:
        s = todo.pop()
        if s in seen or not s.startswith(ORIGIN + "/"):
            continue
        seen.add(s)
        f = root / s[len(ORIGIN) + 1:]
        for loc in re.findall(r"<loc>([^<]+)</loc>", f.read_text()) if f.is_file() else []:
            (todo.append(loc) if loc.endswith(".xml") else sm.add(loc))
    for u in idx:
        if u not in sm:
            findings[u].append(("W", "not-in-sitemap", ""))
    for s in sm:
        if s not in idx:
            findings[s].append(("E", "sitemap-url-not-indexable-canonical", s))
    # Every xml sitemap on disk must be non-empty, and no noindex/404 page may carry hreflang.
    for xml_f in sorted(root.rglob("*sitemap*.xml")):
        txt = xml_f.read_text(errors="replace")
        if "<sitemapindex" not in txt and not re.search(r"<loc>[^<]+</loc>", txt):
            findings[f"{ORIGIN}/{xml_f.relative_to(root).as_posix()}"].append(("E", "empty-sitemap-on-disk", ""))
    for raw_f in sorted(root.rglob("*.html")):
        rel = raw_f.relative_to(root).as_posix()
        if rel.startswith(("_", "debug")):
            continue
        rp = Page()
        rp.feed(raw_f.read_text(errors="replace"))
        if any("noindex" in r for r in rp.robots) and rp.hreflang:
            findings[url_of(raw_f, root)].append(("E", "noindex-has-hreflang", rp.hreflang))
    # Every indexable canonical page must be reachable via at least one incoming link from an indexable page.
    inbound = defaultdict(int)
    for u, p in idx.items():
        base_dir = u.rsplit("/", 1)[0] + "/"
        for href, _txt, _a in p.links:
            if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
                continue
            clean = href.split("#", 1)[0].split("?", 1)[0]
            if clean.startswith(ORIGIN + "/"):
                tgt = clean
            elif clean.startswith("/") and not clean.startswith("//"):
                tgt = ORIGIN + clean
            elif not clean.startswith(("http://", "https://", "//")):
                from urllib.parse import urljoin
                tgt = urljoin(base_dir, clean)
            else:
                continue
            if not tgt.endswith("/") and "." not in tgt.rsplit("/", 1)[-1]:
                tgt += "/"
            if tgt != u:
                inbound[tgt] += 1
    for u in idx:
        if u != f"{ORIGIN}/" and inbound[u] == 0:
            findings[u].append(("W", "orphan-page", ""))
    return idx, findings


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: seo_audit.py <public> [theme ...]", file=sys.stderr)
        return 2
    root, themes = Path(sys.argv[1]), set(sys.argv[2:])
    idx, findings = audit(root)

    def wanted(url: str) -> bool:
        return not themes or url[len(ORIGIN) + 1:].split("/")[0] in themes

    failed = 0
    for url in sorted(findings):
        if not wanted(url):
            continue
        for sev, rule, detail in findings[url]:
            if sev in ("E", "W"):
                failed += 1
                print(f"{sev} {rule} {url[len(ORIGIN):]} {str(detail)[:160]}")
    scope = f"{len(themes)} theme(s)" if themes else "the gallery"
    pages = sum(1 for u in idx if wanted(u))
    print(f"seo: {pages} indexable page(s) in {scope}, {failed} finding(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
