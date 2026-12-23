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
cur_ref: " aria-current=\"page\""
cur_changes: ""
title: "Front-matter keys reference | Docs theme"
description: "Every front-matter key the Docs theme layouts read, grouped by page type, and the content classes that turn HTML into tabs, callouts and endpoints."
keywords: "docs theme front matter, layout keys reference"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "reference"
headline: "Front-matter keys"
lead: "Every key the layouts read and the markup that becomes a component, so a new page can be checked against one list."
crumb: "Front-matter keys"
group_label: "Reference"
toc_1: "Keys on every page"
toc_1_id: "keys-on-every-page"
toc_2: "Documentation page keys"
toc_2_id: "documentation-page-keys"
toc_3: "Home page keys"
toc_3_id: "home-page-keys"
toc_4: "Content classes"
toc_4_id: "content-classes"
prev_href: "/docs/sdks/"
prev_label: "JavaScript and Python"
next_href: "/docs/changelog/"
next_label: "Release notes"
md_url: "/docs/reference.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/reference.md"
crumb_parent: "Reference"
crumb_parent_href: "/docs/api/"
related_1_href: "/docs/configuration/"
related_1_label: "Configure the theme"
related_2_href: "/docs/api/"
related_2_label: "Endpoints"
related_3_href: "/docs/changelog/"
related_3_label: "Release notes"
---

## Keys on every page

The header, footer and page head read these, so every page defines them. `content/content.schema.toml` marks them required, and `ssg` names a missing one at build time.

| Key | What it controls |
| --- | --- |
| `title`, `description` | The page title and meta description |
| `name`, `version_label` | The brand beside the mark, and the version pill that links to the changelog |
| `locale_path`, `base_path` | Link roots for this language and for shared files |
| `nav_start` to `nav_changes`, with `slug_` keys | The five labels in the top navigation and where they point |
| `search_placeholder`, `label_search` and the other `find_` keys | The search field and every message its results panel prints |
| `label_copy`, `label_copied` | The copy button on code and its confirmation |
| `translation_key` | Pairs a page with its translations for `hreflang` |

## Documentation page keys

Pages using `layout: "doc"` add these.

| Key | What it controls |
| --- | --- |
| `crumb`, `crumb_parent`, `crumb_parent_href` | The breadcrumb trail and its `BreadcrumbList` data |
| `toc_1` to `toc_6`, with `_id` | The On this page list; a missing entry is left out |
| `cur_install` and the other `cur_` keys | Which side navigation link carries `aria-current` |
| `prev_href`, `next_href` and their labels | The named previous and next links |
| `md_url` | The Markdown copy behind Copy page and View as Markdown |
| `related_1_href` to `related_3_href`, with labels | Related pages, written by the build script |
| `faq_1_q` to `faq_4_a` | Question and answer pairs, also published as `FAQPage` data |
| `date`, `date_label`, `edit_href` | The Updated date and the Edit this page link |

## Home page keys

The home page uses `layout: "index"`.

| Key | What it controls |
| --- | --- |
| `headline`, `lead`, `hero_meta` | The hero heading, its one-sentence claim and the requirements line |
| `con_tab_1` to `con_tab_3`, `con_code_N`, `con_response` | The request console beside the hero |
| `t1_h` to `t6_h`, with `_kind` and `_body` | The six entry cards |
| `ask_h`, `ask_q`, `ask_a_N` | The Ask the docs band and its example answer |
| `task_1` to `task_4`, with `_href` | The Popular tasks links |

## Content classes

Plain HTML inside Markdown turns into the theme's components:

| Markup | Becomes |
| --- | --- |
| `div.tabs[data-tabs]` with `.tab-panel` children | Code tabs with one copy button |
| `div.callout.callout-note`, `callout-caution`, `callout-sample` | Note, caution and sample-content callouts |
| `section.endpoint` with `.endpoint-doc` and `.endpoint-code` | A two-column endpoint, parameters beside request and response |
| `span.method.method-get` and `put`, `post`, `delete` | An HTTP method badge |
| `dl.params` | A parameter list with types and required flags |
