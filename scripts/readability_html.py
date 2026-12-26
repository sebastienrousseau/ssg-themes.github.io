#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The copy a reader reads: text blocks from a built page's <main>.

A page is parsed into a small tree (html.parser, tolerant of the implicit
</p> and </li> HTML allows) and its <main> walked in document order. Each
block-level element yields a block of its own inline text: a <p>, an <li>,
a heading, or the loose text of a <div>/<section> ("text"). Links inside a
block keep it one block; a block whose every character sits inside links
is flagged `link_only` (a card, a link list or a button row: navigation,
not prose), and one inside a closed <details>, below its summary, `folded`.

Left out, with everything inside them: pre (code blocks), table (data),
nav, footer, form and its controls, dialog, script, style, template,
noscript, svg, math and embedded media, and anything hidden from readers:
the `hidden` attribute, aria-hidden="true", display:none inline, and the
visually-hidden utility classes (visually-hidden, sr-only, ...). Inline
code, kbd and samp become one placeholder term (see CODE_TERM). Text
outside <main> (header, site footer) is never read.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from html.parser import HTMLParser

VOID = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
    "source", "track", "wbr",
})
# Start tags that close an open <p> (HTML's "p end tag omitted" rule).
CLOSES_P = frozenset({
    "address", "article", "aside", "blockquote", "details", "div", "dl",
    "fieldset", "figcaption", "figure", "footer", "form", "h1", "h2", "h3",
    "h4", "h5", "h6", "header", "hr", "main", "menu", "nav", "ol", "p", "pre",
    "section", "table", "ul",
})
# The "button scope" an open <p> cannot be closed across.
P_SCOPE = frozenset({"button", "td", "th", "table", "caption", "template", "object"})
INLINE = frozenset({
    "a", "abbr", "b", "bdi", "bdo", "br", "cite", "data", "del", "dfn", "em",
    "i", "img", "ins", "mark", "q", "s", "small", "span", "strong", "sub",
    "sup", "time", "u", "wbr", "picture", "source",
})
SKIP = frozenset({
    "pre", "code", "kbd", "samp", "table", "nav", "footer", "form", "button",
    "select", "textarea", "input", "label", "output", "dialog", "script",
    "style", "template", "noscript", "svg", "math", "iframe", "object",
    "canvas", "video", "audio", "head", "title",
})
# Inline code is read as one term: a placeholder word keeps the sentence
# it sits in whole (dropping it could start the next sentence in lower case
# and hide the boundary), counts once towards sentence length and, being
# capitalised, stays out of the syllable average like a proper noun.
CODE_TERMS = frozenset({"code", "kbd", "samp"})
CODE_TERM = "Code"
BLOCK_KINDS = frozenset({
    "p", "li", "dd", "dt", "blockquote", "figcaption", "summary", "caption",
    "h1", "h2", "h3", "h4", "h5", "h6",
})
HIDDEN_CLASSES = frozenset({
    "visually-hidden", "visuallyhidden", "sr-only", "screen-reader-text",
    "skip-link", "u-hidden", "hidden",
})
REFRESH_RE = re.compile(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh", re.IGNORECASE)


@dataclass
class Node:
    tag: str
    attrs: dict[str, str]
    parent: Node | None = None
    children: list[Node | str] = field(default_factory=list)


class _Builder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {})
        self.stack = [self.root]

    def _close_until(self, tags: frozenset[str] | set[str], stop: frozenset[str] = frozenset()) -> None:
        for i in range(len(self.stack) - 1, 0, -1):
            tag = self.stack[i].tag
            if tag in stop:
                return
            if tag in tags:
                del self.stack[i:]
                return

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in CLOSES_P:
            self._close_until({"p"}, stop=P_SCOPE)
        if tag == "li":
            self._close_until({"li"}, stop=frozenset({"ul", "ol", "menu"}))
        if tag in ("dt", "dd"):
            self._close_until({"dt", "dd"}, stop=frozenset({"dl"}))
        node = Node(tag, {k: v or "" for k, v in attrs}, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack[-1].tag == tag:
            self.stack.pop()

    def handle_endtag(self, tag: str) -> None:
        if any(node.tag == tag for node in self.stack[1:]):
            self._close_until({tag})

    def handle_data(self, data: str) -> None:
        self.stack[-1].children.append(data)


def parse(html: str) -> Node:
    builder = _Builder()
    builder.feed(html)
    builder.close()
    return builder.root


def iter_nodes(node: Node):
    for child in node.children:
        if isinstance(child, Node):
            yield child
            yield from iter_nodes(child)


def hidden(node: Node) -> bool:
    attrs = node.attrs
    if "hidden" in attrs or attrs.get("aria-hidden", "").lower() == "true":
        return True
    if HIDDEN_CLASSES & set(attrs.get("class", "").split()):
        return True
    return bool(re.search(r"display\s*:\s*none", attrs.get("style", "")))


def skipped(node: Node) -> bool:
    return node.tag in SKIP or hidden(node)


def _has_block(node: Node) -> bool:
    return any(
        isinstance(c, Node) and not skipped(c) and (c.tag not in INLINE or _has_block(c))
        for c in node.children
    )


@dataclass
class Block:
    kind: str
    text: str
    link_only: bool
    folded: bool = False  # inside a closed <details>, below its <summary>


class _Collector:
    """Walks <main>, emitting one Block per run of inline text."""

    def __init__(self) -> None:
        self.blocks: list[Block] = []
        self.parts: list[str] = []
        self.chars = 0
        self.linked = 0
        self.folded = False

    def text(self, data: str, in_link: bool) -> None:
        self.parts.append(data)
        n = len(re.sub(r"\s", "", data))
        self.chars += n
        if in_link:
            self.linked += n

    def flush(self, kind: str) -> None:
        text = re.sub(r"\s+", " ", "".join(self.parts)).strip()
        if text:
            self.blocks.append(Block(kind, text, self.linked == self.chars, self.folded))
        self.parts, self.chars, self.linked = [], 0, 0

    def walk(self, node: Node, kind: str, in_link: bool) -> None:
        closed = node.tag == "details" and "open" not in node.attrs
        for child in node.children:
            if isinstance(child, str):
                self.text(child, in_link)
            elif child.tag == "br":
                self.text(" ", in_link)
            elif child.tag in CODE_TERMS and not hidden(child) and not _has_block(child):
                self.text(f" {CODE_TERM} ", in_link)
            elif skipped(child):
                continue
            elif child.tag in INLINE and not _has_block(child):
                self.walk(child, kind, in_link or child.tag == "a")
            else:
                self.flush(kind)
                outer = self.folded
                self.folded = outer or (closed and child.tag != "summary")
                inner = child.tag if child.tag in BLOCK_KINDS else kind
                self.walk(child, inner, in_link or child.tag == "a")
                self.flush(inner)
                self.folded = outer


@dataclass
class Document:
    lang: str
    noindex: bool
    mains: int
    blocks: list[Block]


def is_redirect(html: str) -> bool:
    return bool(REFRESH_RE.search(html))


def _lang(root: Node) -> str:
    for node in iter_nodes(root):
        if node.tag == "html":
            return "fr" if node.attrs.get("lang", "").lower().startswith("fr") else "en"
    return "en"


def _noindex(root: Node) -> bool:
    return any(
        node.tag == "meta" and node.attrs.get("name", "").lower() == "robots"
        and "noindex" in node.attrs.get("content", "").lower()
        and "data-sample" not in node.attrs  # hidden from search, still read (index_policy.py)
        for node in iter_nodes(root)
    )


def read(html: str) -> Document:
    """Language, robots, <main> count and the copy blocks of one page."""
    root = parse(html)
    mains = [n for n in iter_nodes(root) if n.tag == "main" and not hidden(n)]
    collector = _Collector()
    if mains:
        collector.walk(mains[0], "text", False)
        collector.flush("text")
    return Document(_lang(root), _noindex(root), len(mains), collector.blocks)
