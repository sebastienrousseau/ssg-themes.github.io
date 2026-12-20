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
title: "Front-matter reference | Docs theme for SSG"
description: "Every front-matter key the Docs theme layouts read: what each one controls, which pages need it, and the version that introduced it."
keywords: "docs theme front matter, ssg front matter keys, documentation theme reference"
translation_key: "reference"
headline: "Front-matter keys"
lead: "The layouts read only front matter, so this list is both the configuration surface and the translation checklist. Keys marked Unreleased arrive with the next version."
toc_1: "Keys on every page"
toc_1_id: "keys-on-every-page"
toc_2: "Documentation page keys"
toc_2_id: "documentation-page-keys"
toc_3: "Home page keys"
toc_3_id: "home-page-keys"
cur_install: ""
cur_config: ""
cur_ref: " aria-current=\"page\""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/configuration/"
prev_label: "Configuration"
next_href: "/docs/accessibility/"
next_label: "Accessibility"
layout: "doc"
crumb: "Front-matter keys"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/reference.md"
---

## Keys on every page

The header, footer and page head read these, so every page defines them. `content/content.schema.toml` marks them required, and `ssg` names a missing one at build time.

| Key | What it controls | Since |
| --- | --- | --- |
| `title`, `description` | The page title and meta description | 0.1.0 |
| `name` | The brand name in the header and footer | 0.1.0 |
| `version_label` | The version badge beside the brand and on each page | Unreleased |
| `locale_path`, `base_path` | Link roots for this language and for shared files | 0.1.0 |
| `nav_start`, `nav_guides`, `nav_ref`, `nav_changes` | The four labels in the top navigation | Unreleased |
| `label_copy`, `label_copied` | The copy button and its confirmation | Unreleased |
| `issues_href`, `licence_href` | Where Report a problem and Licence point | Unreleased |
| `translation_key` | Pairs a page with its translations for `hreflang` | 0.1.0 |

## Documentation page keys

Pages using `layout: "doc"` add these.

| Key | What it controls | Since |
| --- | --- | --- |
| `crumb` | The current page's name in the breadcrumb | Unreleased |
| `toc_1` to `toc_3`, with `_id` | The On this page list and its anchors | 0.1.0 |
| `cur_install` and the other `cur_` keys | Which side navigation link carries `aria-current` | 0.1.0 |
| `prev_href`, `next_href` and their labels | The named previous and next links | 0.1.0 |
| `date`, `date_label` | The Updated date, machine-readable and as shown | Unreleased |
| `edit_href` | The Edit this page link | Unreleased |

## Home page keys

The home page uses `layout: "index"`.

| Key | What it controls | Since |
| --- | --- | --- |
| `headline`, `lead` | The hero heading and its one-sentence claim | 0.1.0 |
| `search_placeholder` | The text inside the hero search field | Unreleased |
| `t1_h` to `t5_h`, with `_kind` and `_body` | The five topic cards | Unreleased |
| `task_1` to `task_4`, with `_href` | The Popular tasks links | Unreleased |
| `tab_1`, `tab_2`, with `_code` | The two tabs in the code demo | Unreleased |
