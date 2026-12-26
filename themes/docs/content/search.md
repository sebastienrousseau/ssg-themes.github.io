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
cur_search: " aria-current=\"page\""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "How search and Ask the docs work | Docs"
description: "How the Docs theme's built-in search ranks sections with BM25, stems, synonyms and build-time word vectors, and how Ask the docs quotes its sources."
keywords: "semantic documentation search, ask the docs, static site search"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "search"
headline: "How search and answers work"
lead: "Search reads questions in plain words and ranks heading sections in the browser. Ask the docs answers by quoting those sections, each with its source."
crumb: "Search and answers"
group_label: "Concepts"
toc_1: "What search reads"
toc_1_id: "what-search-reads"
toc_2: "How results are ranked"
toc_2_id: "how-results-are-ranked"
toc_3: "How Ask the docs answers"
toc_3_id: "how-ask-the-docs-answers"
toc_4: "Agents and copy as Markdown"
toc_4_id: "agents-and-copy-as-markdown"
toc_5: "Keyboard"
toc_5_id: "keyboard"
toc_6: "Questions"
toc_6_id: "questions"
faq_1_q: "Does search send my query anywhere?"
faq_1_a: "No. The index is a file on the same site. The browser loads it the first time you use the search field and runs the matching itself."
faq_2_q: "Does Ask the docs use a language model?"
faq_2_a: "No. It selects and quotes sentences from the documentation and cites each one. It cannot invent a step that no page describes."
faq_3_q: "How large is the index?"
faq_3_a: "This demo's English index is about 65 KB, or 21 KB compressed. It loads only the first time you use the search field. The build script prints each index's size, so you see the cost as the documentation grows."
faq_4_q: "Does it work without JavaScript?"
faq_4_a: "The pages, navigation, contents list and code all work without scripts. Search and answers need JavaScript, so the theme hides the search field when scripts are off."
prev_href: "/docs/apps/"
prev_label: "Desktop and command line"
next_href: "/docs/accessibility/"
next_label: "Accessibility"
md_url: "/docs/search.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/search.md"
related_1_href: "/docs/changelog/"
related_1_label: "Release notes"
related_2_href: "/docs/installation/"
related_2_label: "Install the theme"
related_3_href: "/docs/made-with-static-site-generator/"
related_3_label: "The toolchain under the Docs documentation"
---

## What search reads

Search covers every heading section of every page in the reader's language.
The theme's build script splits each page at its `##` and `###` headings. A
result then opens the section that answers the question, not just the page
that holds it. The index is a static JSON file served with the site, and no
query leaves the browser.

## How results are ranked

Search scores each section with BM25, the ranking method most search
engines start from. A match in a page title or a section heading counts for
more than one in body text. Before scoring, the query goes through four
steps:

1. **Stems:** search cuts words down to their stem, so "authenticating",
   "authenticated" and "authentication" meet.
2. **Common words:** it drops words like "how do I", so they do not drown
   out the words that matter.
3. **Synonyms:** it adds words from a short developer vocabulary. A
   question about tokens also finds the page about keys, and one about setup
   finds the install guide.
4. **Related words:** the build script learns word vectors from your own
   pages. Words that often share a section end up close together. Each
   word's nearest neighbours join the query, at a lower weight.

A misspelt word may match nothing. Search then picks the closest word in
the index by the letter triples they share. A word with one letter missing
or swapped still finds the page that spells it right.

## How Ask the docs answers

Type a question, or choose Ask the docs, and the panel builds an answer from
the docs themselves. It takes the best sections and picks the sentences
closest in meaning to the question. It prints them with a numbered link to
each source section.

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Note</strong> The panel quotes answers; it does not write them. No language model runs and nothing goes to a server, so an answer can only say what a page already says. When no section matches well enough, the panel says so and lists the closest pages instead.</p>
</div>

## Agents and copy as Markdown

Every documentation page has Copy page and View as Markdown. Both serve a
plain Markdown copy of the page, written by the same build script.

The site
root holds `llms.txt`, a short index of every page that follows the
llms.txt proposal. It also holds `llms-full.txt`, with every page in reading
order. An assistant can read the whole documentation in one request.

## Keyboard

| Key | Action |
| --- | --- |
| `/` or `Ctrl K` (`⌘ K` on a Mac) | Focus the search field from anywhere |
| `↑ Up` and `↓ Down` | Move through results |
| `Enter` | Open the selected section |
| `Esc` | Close the results, then leave the field |

<section class="faq" aria-labelledby="questions">
<h2 id="questions" class="faq-title">Questions</h2>
<div class="faq-list">
<details class="faq-item"><summary>Does search send my query anywhere?</summary><div class="faq-answer"><p>No. The index is a file on the same site. The browser loads it the first time you use the search field and runs the matching itself.</p></div></details>
<details class="faq-item"><summary>Does Ask the docs use a language model?</summary><div class="faq-answer"><p>No. It selects and quotes sentences from the documentation and cites each one. It cannot invent a step that no page describes.</p></div></details>
<details class="faq-item"><summary>How large is the index?</summary><div class="faq-answer"><p>This demo's English index is about 65 KB, or 21 KB compressed. It loads only the first time you use the search field. The build script prints each index's size, so you see the cost as the documentation grows.</p></div></details>
<details class="faq-item"><summary>Does it work without JavaScript?</summary><div class="faq-answer"><p>The pages, navigation, contents list and code all work without scripts. Search and answers need JavaScript, so the theme hides the search field when scripts are off.</p></div></details>
</div>
</section>
