# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify catalogue identity and publish sitemaps that match demo canonicals."""
import json
import re
import sys
from collections import Counter
from hashlib import sha256
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

DESCRIPTION = re.compile(r'<meta name="description" content="([^"]*)"')
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')
TITLE = re.compile(r"<title>([^<]*)</title>")
NOINDEX = re.compile(r'<meta name="robots" content="[^"]*\bnoindex\b')
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
SITEMAP = f"{{{SITEMAP_NS}}}"


def read_field(pattern, markup, path):
    values = [unescape(value).strip() for value in pattern.findall(markup)]
    if len(values) != 1 or not values[0]:
        raise ValueError(f"{path}: expected one nonempty {pattern.pattern}")
    return values[0]


def publish_sitemap(path, demo_url, metadata):
    directory = path.parent
    sitemap = ElementTree.parse(path)
    root = sitemap.getroot()
    entries = root.findall(f"{SITEMAP}url")
    originless_home = "https://example.com/"
    if not any(node.findtext(f"{SITEMAP}loc") in (demo_url, originless_home) for node in entries):
        # SSG builds can omit the home route from their sitemap. Put it
        # through the same canonical and noindex checks as every other page.
        home = ElementTree.SubElement(root, f"{SITEMAP}url")
        ElementTree.SubElement(home, f"{SITEMAP}loc").text = demo_url
        entries.append(home)

    urls = set()
    for node in entries:
        loc = node.find(f"{SITEMAP}loc")
        if loc is None or not loc.text:
            raise ValueError(f"{path}: sitemap entry with no URL")
        url = loc.text
        if url.startswith(originless_home):
            # Absolute sample permalinks override the SSG base URL in its
            # sitemap plugin. The HTML canonical already uses the demo URL.
            url = demo_url + url.removeprefix(originless_home)
        if not url.startswith(demo_url) or url in urls:
            raise ValueError(f"{path}: unexpected or repeated sitemap URL {url}")
        relative = urlsplit(url).path.removeprefix(urlsplit(demo_url).path)
        page = directory / relative
        if page.is_dir():
            page /= "index.html"
        markup = page.read_text()
        if read_field(CANONICAL, markup, page) != url:
            raise ValueError(f"{page}: canonical differs from sitemap URL {url}")
        if NOINDEX.search(markup):
            root.remove(node)
            continue
        urls.add(url)
        title = read_field(TITLE, markup, page)
        description = read_field(DESCRIPTION, markup, page)
        language = re.search(r'<html lang="([^"]+)"', markup)
        for key, value in (
            ("title", (language[1].casefold() if language else "", title)),
            ("description", description),
        ):
            previous = metadata[key].setdefault(value, page)
            if previous != page:
                raise ValueError(f"{page}: duplicate {key} also used by {previous}")
        loc.text = url
        last_modified = node.find(f"{SITEMAP}lastmod")
        if last_modified is not None and not (last_modified.text or "").strip():
            node.remove(last_modified)

    if demo_url not in urls:
        raise ValueError(f"{path}: theme homepage excluded from indexing")
    ElementTree.register_namespace("", SITEMAP_NS)
    ElementTree.indent(sitemap)
    sitemap.write(path, encoding="utf-8", xml_declaration=True)
    return len(urls)


def verify_catalogue(source, output, origin):
    fields = {name: [] for name in ("use case", "summary", "title", "description", "screenshot")}
    page_count = 0
    metadata = {"title": {}, "description": {}}
    manifests = sorted(source.glob("*/theme.json"))
    for manifest in manifests:
        slug = manifest.parent.name
        if not (manifest.parent / "theme.toml").is_file():
            continue
        theme = json.loads(manifest.read_text())
        directory = output / slug
        home = directory / "index.html"
        markup = home.read_text()
        for field, value in (
            ("use case", theme["use_case"]),
            ("summary", theme["catalogue_description"]),
            ("title", read_field(TITLE, markup, home)),
            ("description", read_field(DESCRIPTION, markup, home)),
            # The card rung lives in the theme source: previews are served
            # from cloudcdn.pro and not published (scripts/cdn_previews.py).
            ("screenshot", sha256((manifest.parent / "images/card.webp").read_bytes()).hexdigest()),
        ):
            fields[field].append(" ".join(value.casefold().split()))
        page_count += publish_sitemap(directory / "sitemap.xml", f"{origin}/{slug}/", metadata)
    catalogue = output / "catalogue-sitemap.xml"
    sitemap = ElementTree.Element(
        "urlset", xmlns=SITEMAP_NS
    )
    pages = ["", *(f"themes/{manifest.parent.name}/" for manifest in manifests)]
    for path in [locale + page for page in pages for locale in ("", "fr/")]:
        entry = ElementTree.SubElement(sitemap, "url")
        ElementTree.SubElement(entry, "loc").text = f"{origin}/{path}"
    ElementTree.indent(sitemap)
    ElementTree.ElementTree(sitemap).write(catalogue, encoding="utf-8", xml_declaration=True)
    page_count += publish_sitemap(catalogue, origin + "/", metadata)
    for field, values in fields.items():
        duplicates = [value for value, count in Counter(values).items() if count > 1]
        if not values or "" in values or duplicates:
            raise ValueError(f"catalogue: missing or duplicate {field}: {duplicates}")
    print(f"theme discovery: {len(fields['title'])} distinct homepages and previews; "
          f"{page_count} sitemap URLs match their canonicals")


if __name__ == "__main__":
    try:
        verify_catalogue(Path("themes"), Path("public"), sys.argv[1].rstrip("/"))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
