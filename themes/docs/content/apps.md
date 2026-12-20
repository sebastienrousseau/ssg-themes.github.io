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
cur_apps: " aria-current=\"page\""
cur_ref: ""
cur_changes: ""
title: "Apps: desktop and command line | Docs"
description: "Install and use the sample Docs desktop app and command line: platforms, install commands, offline reading, keyboard shortcuts and troubleshooting."
keywords: "app documentation, desktop app docs, cli install"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "apps"
headline: "Desktop app and command line"
lead: "Read, search and ask your documentation offline, on macOS, Windows and Linux."
crumb: "Desktop and command line"
group_label: "Guides"
toc_1: "Platforms"
toc_1_id: "platforms"
toc_2: "Install the command line"
toc_2_id: "install-the-command-line"
toc_3: "Read offline"
toc_3_id: "read-offline"
toc_4: "Keyboard shortcuts"
toc_4_id: "keyboard-shortcuts"
toc_5: "Troubleshooting"
toc_5_id: "troubleshooting"
prev_href: "/docs/authentication/"
prev_label: "Authenticate requests"
next_href: "/docs/search/"
next_label: "Search and answers"
md_url: "/docs/apps.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/apps.md"
crumb_parent: "Guides"
crumb_parent_href: "/docs/configuration/"
related_1_href: "/docs/authentication/"
related_1_label: "Authenticate requests"
related_2_href: "/docs/search/"
related_2_label: "Search and answers"
related_3_href: "/docs/installation/"
related_3_label: "Install the theme"
---

<div class="callout callout-sample" role="note">
<p><strong class="callout-h">Sample product</strong> The Docs desktop app and command line are fictional. This page shows how app documentation reads in this theme: platforms, install, shortcuts and troubleshooting.</p>
</div>

## Platforms

| Platform | Minimum version | Architecture |
| --- | --- | --- |
| macOS | 14 Sonoma | Apple silicon and Intel |
| Windows | 11 | x64 and Arm64 |
| Linux | glibc 2.35 | x64 |

## Install the command line

<div class="tabs" data-tabs>
<div class="tab-panel">
<p class="tab-label">macOS</p>

```bash
brew install docs-cli
```

</div>
<div class="tab-panel">
<p class="tab-label">Windows</p>

```powershell
winget install docs-cli
```

</div>
<div class="tab-panel">
<p class="tab-label">Linux</p>

```bash
curl -fsSL https://example.com/docs-cli/install.sh | sh
```

</div>
</div>

## Read offline

The desktop app keeps a copy of your documentation on disk. It searches it with the same index as the website, so search and answers work on a train.

```bash
docs sync          # download the latest pages
docs ask "how do I rotate a key"
```

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| `⌘ K` or `Ctrl K` | Search or ask |
| `⌘ [` and `⌘ ]` | Back and forward |
| `⌘ Shift C` | Copy the page as Markdown |

## Troubleshooting

If `docs sync` reports `401`, someone revoked the stored key: run `docs login` to store a new one. If search finds nothing after an update, run `docs sync --reindex` to rebuild the local index.
