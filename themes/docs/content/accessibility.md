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
screenshot_alt: "The Docs theme: a navy home banner with a request console, entry cards for each kind of documentation, and pages with side navigation, contents and search."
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
cur_a11y: " aria-current=\"page\""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "Accessibility statement | Docs theme"
description: "What the Docs theme guarantees, how each guarantee is measured, and which WCAG AAA criteria a theme cannot decide on its own."
keywords: "wcag aaa documentation theme, accessible docs theme, enhanced contrast"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "a11y"
headline: "Accessibility statement"
lead: "The theme meets every WCAG 2.2 AAA criterion a theme can determine on its own. Each claim below is enforced by a gate in the repository that builds it, and where a criterion depends on your words, this page says so instead of claiming it."
crumb: "Accessibility"
crumb_parent: "Concepts"
crumb_parent_href: "/docs/search/"
group_label: "Concepts"
toc_1: "Conformance"
toc_1_id: "conformance"
toc_2: "How it is measured"
toc_2_id: "how-it-is-measured"
toc_3: "What the theme cannot decide"
toc_3_id: "what-the-theme-cannot-decide"
prev_href: "/docs/search/"
prev_label: "Search and answers"
next_href: "/docs/api/"
next_label: "Endpoints"
md_url: "/docs/accessibility.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/accessibility.md"
related_1_href: "/docs/configuration/"
related_1_label: "Configure the theme"
related_2_href: "/docs/changelog/"
related_2_label: "Release notes"
related_3_href: "/docs/search/"
related_3_label: "Search and answers"
---

## Conformance

The theme targets **WCAG 2.2 level AAA**. Every AAA success criterion that a theme
can determine is met and gated.

Several criteria a documentation theme must satisfy, among them reflow, text
spacing, focus visibility and language of parts, **have no AAA level defined**.
AA, or A, *is* the top of the scale for those. They are listed separately below
so that a level marked "AA" is not mistaken for a gap, and where exceeding the
required threshold was possible, the theme exceeds it.

### Met at AAA

| Criterion | How the theme meets it |
| --- | --- |
| 1.4.6 Contrast (Enhanced) | Every text token pair is at least 7:1 in both colour schemes |
| 1.4.8 Visual Presentation | Paragraphs capped at 70ch, under 80 characters; 1.618 line height, paragraph spacing above 1.5x that, text never justified, and a colour scheme the reader chooses |
| 1.4.9 Images of Text (No Exception) | There are none. Every heading, label and control is live text |
| 2.1.3 Keyboard (No Exception) | Every control is a native link or button; nothing requires a pointer |
| 2.2.3 No Timing | Nothing expires, moves on, or refreshes |
| 2.3.2 Three Flashes | Nothing flashes |
| 2.3.3 Animation from Interactions | The one motion, cards rising into place, is off under `prefers-reduced-motion` |
| 2.4.8 Location | Breadcrumbs on every documentation page, plus `aria-current` on the current item |
| 2.4.10 Section Headings | Every section is introduced by a real heading, in order, with no level skipped |
| 2.4.12 Focus Not Obscured (Enhanced) | No part of a focus ring is covered, hit-tested at every focus stop the gate reaches |
| 2.4.13 Focus Appearance | A 3px ring at a 2px offset, above 4.5:1 against both the component and its background |
| 2.5.5 Target Size (Enhanced) | Every link, button and control is at least 44 by 44 pixels |
| 2.5.6 Concurrent Input Mechanisms | Keyboard, pointer and touch all work at once; none is switched off |
| 3.2.5 Change on Request | Nothing navigates, opens or reloads on its own; search results open only on Enter or a click |

### Criteria with no AAA level, met at the highest defined

| Criterion | Highest level | How the theme meets it |
| --- | --- | --- |
| 1.4.10 Reflow | AA | One column at 320px and at 400% zoom, with no horizontal scrolling |
| 1.4.11 Non-text Contrast | AA | **4.5:1** for focus rings and control borders, where the criterion asks 3:1 |
| 1.4.12 Text Spacing | AA | Survives the reader overriding line, word, letter and paragraph spacing |
| 2.4.7 Focus Visible | AA | Focus is restyled, never removed |
| 2.4.11 Focus Not Obscured (Minimum) | AA | Met at the Enhanced level above, which subsumes it |
| 2.4.1 Bypass Blocks | A | A skip link, and landmarks on every region |
| 3.1.2 Language of Parts | AA | Each language link carries its own `lang` and `hreflang` |

The search field is a combobox: results are announced as a count, the selected result is exposed with `aria-activedescendant`, and answers carry their sources as ordinary links.

The current page in a navigation list is marked with `aria-current`, not colour
alone, which is 1.4.1 Use of Colour.

## How it is measured

Contrast is not eyeballed, and neither is anything else here. Two checks run
against the built site, in both colour schemes:

- `make check-contrast` checks every token pair, light and dark.
- `make check-aaa` checks rendered contrast, target size, reflow and focus in a real browser.

`check-contrast` parses the stylesheet and computes the ratio for every pair
the theme renders. `check-aaa` goes further, because a token can pass in
isolation and still be painted on a ground it was never paired with: it reads
the *computed* colour of every text run as the browser drew it, measures every
target, resizes every page across a range of viewports asserting nothing scrolls
sideways, and tabs through every page at several widths hit-testing each focus ring.

Focus is checked by paint order rather than by overlapping rectangles, because
the two disagree: the skip link deliberately overlaps the masthead and is
perfectly visible on top of it. Only asking the browser what it would hand a
click at a given point tells you which is which.

Any failure returns a non-zero exit code and names the page, the viewport, the
element and the measurement it missed.

## What the theme cannot decide

A theme can guarantee presentation. It cannot guarantee the things WCAG asks of
the words inside it, and claiming otherwise would be the kind of assertion this
page exists to avoid.

- **3.1.5 Reading Level (AAA)** depends on your prose, not the template.
- **2.4.9 Link Purpose, Link Only (AAA)** depends on your link text. The theme names
  the destination in its own navigation ("Configuration" rather than "read
  more"), but your content is yours.
- **3.1.3 Unusual Words** and **3.1.4 Abbreviations (AAA)** ask for glossaries
  and expansions that only an author can supply.
- **1.2.x Media alternatives** apply only if you add audio or video; the theme
  ships none.
- **Image alternative text** is yours to write. The theme's own logo is
  decorative and hidden from assistive technology, because the brand name
  follows it as text.

If a criterion is not listed anywhere on this page, treat it as unverified
rather than met.
