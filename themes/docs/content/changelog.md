---
language: "en"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/docs/"
base_path: "/docs/"
home_rel: ""
en_current: " aria-current=\"true\""
fr_current: ""
name: "Docs"
short_name: "Docs"
version_label: "v0.1.0"
author: "SSG Theme Suite"
label_version: "Release notes for version 0.1.0"
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_docs: "Documentation"
label_docs_nav: "Documentation sections"
label_footer_nav: "Documentation"
label_project: "Project"
label_crumbs: "Breadcrumb"
label_pager: "Previous and next page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_updated: "Updated"
label_edit: "Edit this page on GitHub"
label_report: "Report a problem"
label_licence: "Licence"
label_security: "Security"
label_copy: "Copy"
label_copied: "Copied"
label_copy_page: "Copy page"
label_copy_page_title: "Copy this page as Markdown"
label_view_md: "View as Markdown"
label_related: "Related pages"
label_ask: "Ask the docs"
label_search: "Search the documentation"
search_placeholder: "Search or ask"
find_results: "Sections"
find_answer: "Answer from the docs"
find_answer_note: "Quoted from these pages, not generated. Nothing leaves your browser."
find_sources: "Sources"
find_none: "No section matches. Try fewer or different words."
find_no_answer: "The docs do not answer this directly. The closest sections are below."
find_count: "{n} sections found"
find_hint: "Enter to open, Esc to close"
find_loading: "Loading the index"
nav_home: "Home"
nav_start: "Get started"
nav_guides: "Guides"
nav_concepts: "Concepts"
nav_ref: "Reference"
nav_changes: "Changelog"
grp_start: "Get started"
grp_guides: "Guides"
grp_concepts: "Concepts"
grp_api: "API reference"
grp_sdks: "SDKs and libraries"
grp_apps: "Apps"
grp_ref: "Reference"
grp_changes: "Changelog"
side_install: "Install the theme"
side_quickstart: "API quickstart"
side_config: "Configure the theme"
side_auth: "Authenticate requests"
side_search: "Search and answers"
side_a11y: "Accessibility"
side_api: "Endpoints"
side_sdks: "JavaScript and Python"
side_apps: "Desktop and command line"
side_ref: "Front-matter keys"
side_changes: "Release notes"
footer_note: "Docs is the sample brand of this theme. The API, libraries and apps it documents are fictional; the theme pages describe the real theme."
copyright: "© 2026 SSG Theme Suite. Licensed under MIT or Apache-2.0."
screenshot_alt: "The Docs theme: a calm white home page with an install command and topic tiles, and pages with a topic navigator, a reading column and On this page."
issues_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/issues"
licence_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/LICENSE-MIT"
security_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/SECURITY.md"
date: "2026-12-20"
date_label: "20 December 2026"
label_made_with: "Made with Static Site Generator"
slug_made_with: "made-with-static-site-generator/"
sample_badge: "Sample product"
slug_install: "installation"
slug_quickstart: "quickstart"
slug_config: "configuration"
slug_auth: "authentication"
slug_search: "search"
slug_a11y: "accessibility"
slug_api: "api"
slug_sdks: "sdks"
slug_apps: "apps"
slug_ref: "reference"
slug_changes: "changelog"
cur_install: ""
cur_quickstart: ""
cur_config: ""
cur_auth: ""
cur_search: ""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: " aria-current=\"page\""
title: "Release notes: what changed | Docs theme"
description: "Release notes for the Docs theme in Keep a Changelog format: semantic search, Ask the docs, API and SDK layouts, and the golden-ratio redesign."
keywords: "docs theme changelog, release notes"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "changelog"
headline: "What changed, version by version"
lead: "Each release of the theme, newest first, grouped into Added, Changed, Fixed and Removed."
crumb: "Release notes"
group_label: "Reference"
toc_1: "Unreleased"
toc_1_id: "unreleased"
toc_2: "Version 0.1.0"
toc_2_id: "version-0-1-0"
toc_3: "About this format"
toc_3_id: "about-this-format"
prev_href: "/docs/reference/"
prev_label: "Front-matter keys"
md_url: "/docs/changelog.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/changelog.md"
crumb_parent: "Reference"
crumb_parent_href: "/docs/api/"
related_1_href: "/docs/search/"
related_1_label: "Search and answers"
related_2_href: "/docs/configuration/"
related_2_label: "Configure the theme"
related_3_href: "/docs/reference/"
related_3_label: "Front-matter keys"
---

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
