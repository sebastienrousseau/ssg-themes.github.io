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
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "Made with Static Site Generator | Docs"
description: "Which parts of the Docs documentation Static Site Generator compiles, from side navigation to llms.txt, and what the Skeletonic stylesheet lays out."
keywords: "docs theme colophon, static site generator, skeletonic css"
headline: "The toolchain under the Docs documentation"
lead: "A short reference for the toolchain under these docs: what compiles them, what styles them, and where each project lives."
schema: "page"
changefreq: "monthly"
layout: "page"
translation_key: "made-with-static-site-generator"
crumb: "The toolchain under the Docs documentation"
md_url: "/docs/made-with-static-site-generator.md"
related_1_href: "/docs/installation/"
related_1_label: "Install the theme"
related_2_href: "/docs/search/"
related_2_label: "Search and answers"
related_3_href: "/docs/changelog/"
related_3_label: "Release notes"
---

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
tabs are small scripts served from the same origin; the search index is a
static file the theme's build script writes next to the pages. The pages
read correctly with scripts switched off.

Docs is a sample product. Compare other layouts in the
[SSG themes gallery](https://themes.static-site-generator.com/).
