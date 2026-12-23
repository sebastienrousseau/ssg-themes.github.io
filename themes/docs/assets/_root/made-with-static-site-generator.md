# The toolchain under the Docs documentation

> A short reference for the toolchain under these docs: what compiles them, what styles them, and where each project lives.

## Build step

| Input | Output |
| --- | --- |
| Markdown pages with front matter | One HTML file per page, English and French |
| Theme templates | Side navigation, contents column, code tabs |
| Site configuration | Sitemap, feeds and hreflang alternates |

[Static Site Generator](https://static-site-generator.com/) performs that whole table in one command and
writes static files only. Report problems or read the source in the
[static-site-generator repository](https://github.com/sebastienrousseau/static-site-generator).

## Stylesheet

Callouts, code blocks, tables and the three-column docs grid use
[Skeletonic](https://skeletonic.com/) as their base. The Docs theme loads Skeletonic first and
its own `styles.css` second, so a site can retheme Docs without touching
the base.

## Runtime

There is no server code. Search, Ask the docs, copy buttons and code
tabs are small scripts served from the same origin. The search index is a
static file that the theme's build script writes next to the pages. The pages
read correctly with scripts switched off.

Docs is a sample product. Compare other layouts in the
[SSG themes gallery](https://themes.static-site-generator.com/).
