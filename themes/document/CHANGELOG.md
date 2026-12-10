# Changelog

## [1.0.0] - Unreleased

### Added

- Document: a documentation site for a document-format library with a playground, with a language menu, a hero home page with code tabs and a comparison table, docs pages with a sidebar, breadcrumbs, contents, a copy-as-Markdown button and a pager, a prose page and a 404.
- Anonymous layouts: the site name, links, labels, software facts, images, CSP origins and copyright holder are front matter, so a site keeps its brand in its own content.
- Sample content for a generic library at example.com in English and French, MIT-licensed like the layouts. Its playground page checks that a document is well-formed with a small scanner that reads the input as a string and writes results as text, from a script that only that page loads.

### Fixed

- The copy-as-Markdown button's hover state drew the accent on `--line`, under 2:1 in both schemes; it now uses `--surface-soft`, above 8:1.
