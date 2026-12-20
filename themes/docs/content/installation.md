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
cur_install: " aria-current=\"page\""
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
title: "Install the theme | Docs documentation template"
description: "Install the Docs documentation template for SSG: copy one directory, build the search index with one script and build the site with one command."
keywords: "install docs theme, ssg documentation template setup"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "install"
headline: "Install the Docs theme"
lead: "Copy the theme into your site, build its search index and run the generator. No package manager, bundler or server is involved."
crumb: "Install the theme"
group_label: "Get started"
toc_1: "Requirements"
toc_1_id: "requirements"
toc_2: "Add the theme"
toc_2_id: "add-the-theme"
toc_3: "Build the search index"
toc_3_id: "build-the-search-index"
toc_4: "Build the site"
toc_4_id: "build-the-site"
prev_href: "/docs/"
prev_label: "Home"
next_href: "/docs/quickstart/"
next_label: "API quickstart"
md_url: "/docs/installation.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/installation.md"
related_1_href: "/docs/made-with-static-site-generator/"
related_1_label: "The toolchain under the Docs documentation"
related_2_href: "/docs/configuration/"
related_2_label: "Configure the theme"
related_3_href: "/docs/search/"
related_3_label: "Search and answers"
---

## Requirements

The theme needs the `ssg` binary, version 0.0.56 or newer, and nothing else: no Node toolchain, no bundler and no package manager step. It is Markdown, HTML templates, one stylesheet and two small scripts.

```bash
ssg --version
```

## Add the theme

Copy the `docs` directory into your site's `themes/` directory:

<div class="tabs" data-tabs>
<div class="tab-panel">
<p class="tab-label">Linux and macOS</p>

```bash
cp -r themes/docs /path/to/your-site/themes/
```

</div>
<div class="tab-panel">
<p class="tab-label">Windows</p>

```powershell
Copy-Item -Recurse themes\docs C:\path\to\your-site\themes\
```

</div>
</div>

The theme brings its own `ssg.toml`. Point it at your content and output with three keys:

| Key | What it does |
| --- | --- |
| `content_dir` | Where your Markdown lives |
| `template_dir` | The theme's `_layouts` directory |
| `output_dir` | Where the built site is written |

## Build the search index

Search and Ask the docs read a static index that the theme's own script builds from your Markdown. Run it whenever a page changes, then commit what it writes:

```bash
python3 themes/docs/tools/build_search.py
```

The script needs Python 3.11 or newer and its standard library only. It writes one index per language, a Markdown copy of every page, `llms.txt`, `llms-full.txt` and the related-pages links at the foot of each page.

## Build the site

Run the generator against the theme's configuration:

```bash
ssg build -f themes/docs/ssg.toml
```

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Note</strong> The output is a static site with no server code. Reading it needs no JavaScript; scripts add search, answers, code tabs, copy buttons and the colour-scheme control.</p>
</div>

Continue to the [API quickstart](/docs/quickstart/) to see how a product's first request reads in this theme, or to [Configure the theme](/docs/configuration/) to set your own labels and languages.
