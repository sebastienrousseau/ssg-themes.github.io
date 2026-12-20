---
form_origin: "https://example.com"
author: "SSG Theme Suite"
language: "en"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
locale_path: "/docs/"
base_path: "/docs/"
home_rel: ""
en_current: " aria-current=\"true\""
fr_current: ""
slug_install: "installation"
slug_config: "configuration"
slug_ref: "reference"
slug_a11y: "accessibility"
slug_changes: "changelog"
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
label_copy: "Copy"
label_copied: "Copied"
nav_home: "Home"
nav_start: "Get started"
nav_guides: "Guides"
nav_ref: "Reference"
nav_changes: "Changelog"
nav_install: "Installation"
nav_config: "Configuration"
nav_fields: "Front-matter keys"
nav_a11y: "Accessibility"
grp_start: "Get started"
grp_guides: "Guides"
grp_ref: "Reference"
grp_releases: "Releases"
name: "Tarnel"
short_name: "Tarnel"
version_label: "v0.1.0"
footer_note: "Tarnel is a fictional sample brand. These pages document the Docs theme for Static Site Generator."
copyright: "© 2026 SSG Theme Suite. Licensed under MIT or Apache-2.0."
screenshot_alt: "The Docs portal theme, branded with the fictional Tarnel: a search-first home page with topic cards, and documentation pages with side navigation and an in-page contents list."
issues_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/issues"
licence_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/LICENSE-MIT"
security_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/SECURITY.md"
label_security: "Security"
search_placeholder: "Search the documentation"
date: "2026-12-20"
date_label: "20 December 2026"
title: "Made with Static Site Generator | Tarnel docs"
description: "Which parts of the Tarnel documentation Static Site Generator compiles, from side navigation to llms.txt, and what the Skeletonic stylesheet lays out."
keywords: "docs theme colophon, static site generator, skeletonic css"
translation_key: "made-with-static-site-generator"
headline: "The toolchain under the Tarnel docs"
lead: "A short reference for the toolchain under these docs: what compiles them, what styles them, and where each project lives."
cur_install: ""
cur_config: ""
cur_ref: ""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/reference/"
prev_label: "Front-matter keys"
next_href: "/docs/changelog/"
next_label: "Changelog"
layout: "page"
crumb: "Made with Static Site Generator"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/accessibility.md"
---

## Build step

| Input | Output |
| --- | --- |
| Markdown pages with front matter | One HTML file per page, English and French |
| Theme templates | Side navigation, contents column, code tabs |
| Site configuration | Sitemap and `llms.txt` |

[Static Site Generator](https://static-site-generator.com/) performs that whole table in one command and
writes static files only. Report problems or read the source in the
[static-site-generator repository](https://github.com/sebastienrousseau/static-site-generator).

## Stylesheet

Callouts, code blocks, tables and the three-column docs grid use
[Skeletonic](https://skeletonic.com/) as their base. The Docs theme loads Skeletonic first and
its own `styles.css` second, so a site can retheme Tarnel without touching
the base.

## Runtime

There is no server code. Search, copy buttons and code tabs are small
scripts served from the same origin, and the pages read correctly with
scripts switched off.

Tarnel is a sample product. Compare other layouts in the
[SSG themes gallery](https://themes.static-site-generator.com/).
