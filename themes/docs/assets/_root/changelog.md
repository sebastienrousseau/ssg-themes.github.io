# What changed, version by version

> Each release of the theme, newest first, grouped into Added, Changed, Fixed and Removed.

## Unreleased

### Added

- Search with natural-language matching: sections ranked with BM25, stems, synonyms, word vectors learned from your pages at build time, and typo tolerance. It is the site's only search field.
- Ask the docs: answers quoted from the best-matching sections, each sentence cited, with no language model and no network request.
- Copy page and View as Markdown on every documentation page, with `llms.txt` and `llms-full.txt` at the site root.
- Related pages at the foot of each page, chosen by the build script from shared vocabulary.
- API reference, SDK and app documentation layouts: endpoints with method badges and parameters beside their request and response, code tabs per language, and sample-content callouts.
- `FAQPage` data for question sections, `TechArticle` on every documentation page, `SoftwareApplication` on the home page.

### Changed

- The side navigation follows Diataxis in four groups: Get started, Guides, Concepts and Reference.
- A calmer layout: a white home page with topic tiles, a topic navigator beside one reading column, and code listings that follow the light or dark scheme.
- Text uses the platform's own interface face and code its monospace face, so no font is downloaded.
- Spacing, type and widths derive from the golden ratio; the header, page and footer share one width.
- The palette is neutral grey with one violet accent. Every pair is still checked at WCAG AAA in both schemes.

### Fixed

- Choosing Search the documentation on the home page opened a second search bar instead of searching. There is now one search field, in the header, on every page.

### Removed

- The generator's own search widget, replaced by the theme's search.

## Version 0.1.0

Released on 30 August 2026.

- First release: side navigation, in-page contents, breadcrumbs and named previous and next links.
- Light and dark colour schemes, with every token pair checked at WCAG AAA by `scripts/contrast.py`.
- Targets of at least 44 by 44 pixels, English and French content, and a typed front-matter contract.

## About this format

Entries are grouped as Added, Changed, Fixed and Removed, following [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/). Unreleased collects changes merged since the last version.
