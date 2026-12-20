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
title: "Changelog | Docs theme for SSG"
description: "Release notes for the Docs documentation theme: what each version added, changed and fixed, in Keep a Changelog format."
keywords: "docs theme changelog, release notes, documentation theme versions"
translation_key: "changelog"
headline: "What changed, version by version"
lead: "Every notable change to the theme, newest first. The format follows Keep a Changelog, and the theme's own CHANGELOG.md holds the same entries."
toc_1: "Unreleased"
toc_1_id: "unreleased"
toc_2: "Version 0.1.0"
toc_2_id: "version-0-1-0"
toc_3: "About this format"
toc_3_id: "about-this-format"
cur_install: ""
cur_config: ""
cur_ref: ""
cur_a11y: ""
cur_changes: " aria-current=\"page\""
prev_href: "/docs/accessibility/"
prev_label: "Accessibility"
next_href: "/docs/"
next_label: "Home"
layout: "doc"
crumb: "Changelog"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/changelog.md"
---

## Unreleased

### Changed

- The home page is a documentation portal: a search field first, then topic cards, popular tasks, a live code demo and a closing call to action.
- Documentation pages group the side navigation into Get started, Guides, Reference and Releases, and show a version badge and an Updated date under the title.
- The palette moves to an indigo accent. Every pair is still checked at WCAG AAA in both schemes.

### Added

- A front-matter reference page and this changelog page, in English and French.
- Code tabs per platform, a copy button on every code block, and note and caution callouts.
- Edit this page and Report a problem links at the end of each documentation page.

### Fixed

- The terminal title bar on the home page stopped halfway across its window.
- Code colours followed the operating system rather than the theme's own light and dark control.
- Narrow table columns split words in the middle, such as "Criterio" and "n".

### Removed

- The stock photograph on the home page, in favour of the theme's own interface.

## Version 0.1.0

Released on 30 August 2026.

- First release: side navigation, in-page contents, breadcrumbs and named previous and next links.
- Light and dark colour schemes, with every token pair checked at WCAG AAA by `scripts/contrast.py`.
- Targets of at least 44 by 44 pixels, English and French content, and a typed front-matter contract.

## About this format

Entries are grouped as Added, Changed, Fixed and Removed, following [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/). Unreleased collects changes merged since the last version.
