# Changelog

All notable changes to the Docs theme are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The demo's
`changelog` page (`notes-de-version` in French) carries the same entries.

## [Unreleased]

### Changed

- A calmer documentation-browser layout: a white home page with six topic
  tiles and the install command in place of the navy hero and request
  console, a topic navigator in four Diataxis groups (Get started, Guides,
  Concepts, Reference), the page group as an eyebrow above each title, Copy
  page, View as Markdown and Ask the docs as quiet text actions, and code
  listings that follow the light or dark scheme. The header version badge,
  the per-page badges, the footer's duplicate documentation column and the
  closing band are gone.
- Text uses Skeletonic's system stack and code its monospace stack: no
  font is downloaded.
- Neutral grey palette with one violet accent, AAA in both schemes.
- Docs is now the gallery's one documentation theme and absorbs Manual, API
  and Library: Diataxis navigation (Get started, Guides, Concepts, API
  reference, SDKs and libraries, Apps, Changelog), the API theme's
  two-column reference and request console, and the Library palette.
- One search field in the masthead. Clicking search no longer opens a
  second bar: SSG's own search button and dialog are no longer injected.
- Spacing, type and widths come from the golden ratio.

### Added

- Semantic search built at compile time: BM25 over heading sections,
  stems, synonyms, prefix and typo matching, and word vectors learned from
  the pages. Static JSON, no third-party service.
- Ask the docs: extractive answers quoted from the pages, each sentence
  linked to its source.
- Copy page as Markdown, a `.md` copy of every page, `llms.txt` and
  `llms-full.txt`, related pages, and FAQPage, TechArticle and
  SoftwareApplication structured data.
- Pages: quickstart, authentication, API reference, SDKs and libraries,
  and apps, in English and French.
- Code tabs per platform, a copy button on every code block, and note and
  caution callouts.
- Edit this page and Report a problem links on each documentation page.

### Fixed

- The terminal title bar on the home page stopped halfway across its window:
  Skeletonic caps paragraphs at 65ch and the bar was a paragraph.
- Code colours followed the operating system rather than the theme's own
  light and dark control.
- Narrow table columns split words in the middle.

### Removed

- The stock photograph on the home page.
- The indigo palette and the Tarnel sample brand, replaced by the Library
  palette and the Docs sample brand.

## [0.1.0]: 2026-08-30

### Added

- Initial release: a documentation theme following the U.S. Web Design System
  documentation-page pattern: side navigation, in-page contents, breadcrumb
  and named prev/next pagination.
- Light and dark colour schemes, both verified at WCAG AAA. Every token pair
  the theme renders is asserted at 7:1 for text and 3:1 for non-text by
  `scripts/contrast.py`, in both schemes, so a failing palette cannot build.
- 44 by 44 pixel minimum on every interactive target, meeting WCAG 2.5.5 at
  AAA rather than the 24 pixel AA minimum.
- English and French content, with `translation_key` on every page so
  `hreflang` alternates are generated and a missing translation fails
  validation.
- A typed front-matter contract in `content/content.schema.toml`, separating
  the 37 fields the shell needs on every page from the 48 that belong to a
  single layout.
- Colour-scheme control that cycles system, light and dark: including back
  to system, which a two-way switch cannot express.
- `make check-aaa`: two Playwright suites measuring what a browser paints
  rather than what the stylesheet declares: rendered contrast against
  computed backgrounds, 44px targets, heading order, landmarks, accessible
  names and 1.4.8 paragraph spacing across 8 pages and both colour schemes,
  plus reflow across 11 viewports (176 combinations).
- Non-text contrast held to 4.5:1 rather than the 3:1 of WCAG 1.4.11, which
  has no AAA level. Opt-in per theme, because raising it for every theme
  would fail four of them on a rule they never claimed.

### Fixed during development

- `.prose > * + *` matched nothing: the generator wraps rendered Markdown in
  its own element, so every paragraph had 0px spacing where 1.4.8 requires
  1.5x the line height. The rule read correctly and did nothing: found by
  measuring the page rather than trusting the stylesheet.
- The syntax highlighter labels shell tokens with the scope name `shell`,
  which collided with the layout container class of the same name and gave
  every token 21px of horizontal padding: `ssg --version` rendered as
  `ssg  --  version`. The container is renamed, and box properties are
  neutralised inside code blocks so the whole class of collision cannot
  recur.
- A markdown table forced a 320px viewport to 337px until cell content was
  allowed to break, and long shell commands now wrap rather than scroll
  below the reading width.
