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
title: "Installation guide | Docs theme for SSG"
description: "Install the Docs documentation theme for Static Site Generator: copy the directory, set three paths in ssg.toml and build with one command."
keywords: "install docs theme, ssg documentation theme setup"
translation_key: "install"
headline: "Install the Docs theme"
lead: "Copy the theme into your site, point the generator at its configuration, and build. There is no package to install and no build step of its own."
toc_1: "Requirements"
toc_1_id: "requirements"
toc_2: "Add the theme"
toc_2_id: "add-the-theme"
toc_3: "Build the site"
toc_3_id: "build-the-site"
cur_install: " aria-current=\"page\""
cur_config: ""
cur_ref: ""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/"
prev_label: "Home"
next_href: "/docs/configuration/"
next_label: "Configuration"
layout: "doc"
crumb: "Installation"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/installation.md"
---

## Requirements

The theme needs the `ssg` binary, version 0.0.56 or newer, and nothing else. There is no Node toolchain, no bundler and no package manager step: the theme is Markdown, HTML templates and one stylesheet.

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

The theme brings its own `ssg.toml`. Point it at your content and output by editing three keys:

| Key | What it does |
| --- | --- |
| `content_dir` | Where your Markdown lives |
| `template_dir` | The theme's `_layouts` directory |
| `output_dir` | Where the built site is written |

## Build the site

Run the generator against the theme's configuration:

```bash
ssg build -f themes/docs/ssg.toml
```

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Note</strong> The output is a complete static site with no runtime and no server requirements. Reading it needs no JavaScript; scripts add search, code tabs, copy buttons and the colour-scheme control.</p>
</div>

Continue to [Configuration](/docs/configuration/) to set your own labels and languages.
