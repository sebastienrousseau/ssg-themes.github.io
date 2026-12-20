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
cur_config: " aria-current=\"page\""
cur_auth: ""
cur_search: ""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "Configure labels, languages and colour | Docs"
description: "Configure the Docs theme: every label is front matter, languages are directories, colour lives in tokens and proportions follow the golden ratio."
keywords: "configure docs theme, front matter labels, add language"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "config"
headline: "Configure the theme"
lead: "Labels, languages, colour and proportions are each set in one place, so a change never means editing a template."
crumb: "Configure the theme"
group_label: "Guides"
toc_1: "Front matter"
toc_1_id: "front-matter"
toc_2: "Side navigation"
toc_2_id: "side-navigation"
toc_3: "Adding a language"
toc_3_id: "adding-a-language"
toc_4: "Colour tokens"
toc_4_id: "colour-tokens"
toc_5: "Proportions"
toc_5_id: "proportions"
prev_href: "/docs/quickstart/"
prev_label: "API quickstart"
next_href: "/docs/authentication/"
next_label: "Authenticate requests"
md_url: "/docs/configuration.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/configuration.md"
related_1_href: "/docs/changelog/"
related_1_label: "Release notes"
related_2_href: "/docs/reference/"
related_2_label: "Front-matter keys"
related_3_href: "/docs/accessibility/"
related_3_label: "Accessibility"
---

## Front matter

No layout holds a hard-coded sentence. Navigation labels, button text, breadcrumb names and search prompts are all front-matter keys. So is the word "Copy" on code blocks. Translating the theme never means editing HTML.

```yaml
nav_start: "Get started"
label_toc: "On this page"
search_placeholder: "Search or ask a question"
```

<div class="callout callout-caution" role="note">
<p><strong class="callout-h">Caution</strong> <code>content/content.schema.toml</code> marks each key every page needs as required, and <code>ssg</code> names it if it is missing. Any other key a page leaves out renders empty; it does not fall back to English. Check new pages against the <a href="/docs/reference/">front-matter reference</a>.</p>
</div>

## Side navigation

The side navigation follows the Diataxis split: Get started, Guides, Concepts, then the reference areas for the API, the SDKs and libraries, and the apps. Each link has a `cur_` key. The page it names sets that key to ` aria-current="page"`. That highlights the link and tells screen readers where they are.

## Adding a language

Declare the locale in `ssg.toml`:

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr", "de"]
url_prefix = "sub_path"
```

Then add `content/de/` with one file per page. Pages that share a `translation_key` are translations of each other; the build uses that key to write the `hreflang` links. Search builds one index per language, so a German reader searches German pages.

## Colour tokens

The theme declares each colour once, as a custom property, and uses it nowhere else:

```css
--ink: #1d1d1f;      /* body text       */
--ink-soft: #3a3a3c; /* secondary text  */
--accent: #4a2fbd;   /* links, buttons  */
--surface: #f5f5f7;  /* tiles and code  */
```

CI checks every pair, so a token that fails contrast fails the build. See [Accessibility](/docs/accessibility/) for the thresholds.

## Proportions

Spacing, type and widths all derive from the golden ratio, 1.618.

Spacing steps are 0.382, 0.618, 1, 1.618, 2.618, 4.236 and 6.854 rem. Type steps multiply by the square root of 1.618. The page width is the reading measure times 1.618. Change `--measure` and the rest of the layout follows.
