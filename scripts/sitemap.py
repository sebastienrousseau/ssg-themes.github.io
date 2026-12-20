# SPDX-License-Identifier: MIT
"""Build a theme's sitemap from its generated, indexable canonical pages.

SSG 0.0.77 can generate an empty sitemap or assign modification dates to the
wrong URLs. Canonical links identify the built pages; unverified dates are
omitted until publishers can supply accurate significant-change dates.

The gallery runs it on every theme after the build, and every theme's
download ships a copy as `<theme>/sitemap.py`. A page whose canonical names
another page is an alias of it, so it is left out rather than listed twice.
"""
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

SITEMAP = 'http://www.sitemaps.org/schemas/sitemap/0.9'


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'link' and 'canonical' in values.get('rel', '').lower().split():
            self.canonicals.append(values.get('href', ''))
        if tag == 'meta' and values.get('name', '').lower() == 'robots':
            self.noindex |= 'noindex' in {
                token.strip() for token in values.get('content', '').lower().split(',')
            }


def canonical(path):
    page = PageMetadata()
    page.feed(path.read_text(encoding='utf-8'))
    if page.noindex:
        return None
    if len(page.canonicals) != 1 or not page.canonicals[0]:
        raise ValueError(f'{path} must have one canonical URL')
    return page.canonicals[0]


def build_sitemap(path: Path) -> int:
    root = path.parent
    home = canonical(root / 'index.html')
    if not home:
        raise ValueError('the homepage must be indexable')
    home_parts = urlsplit(home)
    if home_parts.scheme not in ('http', 'https') or not home_parts.netloc:
        raise ValueError('the homepage canonical must be an absolute HTTP URL')
    prefix = home_parts.path.rstrip('/') + '/'
    urls = set()
    for page in sorted(root.rglob('*.html')):
        relative = page.relative_to(root)
        if relative.name == '404.html' or '404' in relative.parts:
            continue
        url = canonical(page)
        if url is None:
            continue
        parts = urlsplit(url)
        if (parts.scheme, parts.netloc) != (home_parts.scheme, home_parts.netloc):
            raise ValueError(f'{page} has a canonical on a different origin')
        if not parts.path.startswith(prefix) or parts.query or parts.fragment:
            raise ValueError(f'{page} has a canonical outside the site root')
        own = home.rstrip('/') + '/' + relative.as_posix()
        if url not in (own, own.removesuffix('index.html')):
            continue
        if url in urls:
            raise ValueError(f'{page} has a duplicate canonical URL')
        urls.add(url)
    if home not in urls:
        raise ValueError('homepage is missing from the sitemap')
    ET.register_namespace('', SITEMAP)
    urlset = ET.Element(f'{{{SITEMAP}}}urlset')
    for url in sorted(urls):
        entry = ET.SubElement(urlset, f'{{{SITEMAP}}}url')
        ET.SubElement(entry, f'{{{SITEMAP}}}loc').text = url
    tree = ET.ElementTree(urlset)
    ET.indent(tree)
    tree.write(path, encoding='utf-8', xml_declaration=True)
    return len(urls)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: sitemap.py path/to/sitemap.xml')
    print(f'sitemap: listed {build_sitemap(Path(sys.argv[1]))} indexable canonical pages')
