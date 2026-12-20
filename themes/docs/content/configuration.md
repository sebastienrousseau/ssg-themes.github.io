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
title: "Configuration guide | Docs theme for SSG"
description: "Configure the Docs documentation theme: front-matter labels for every visible string, new languages by directory and AAA-checked colour tokens."
keywords: "configure docs theme, ssg i18n, documentation navigation labels"
translation_key: "config"
headline: "Configure the theme"
lead: "Every visible string comes from front matter rather than from markup, which is what makes a new language a directory rather than a fork."
toc_1: "Front matter"
toc_1_id: "front-matter"
toc_2: "Adding a language"
toc_2_id: "adding-a-language"
toc_3: "Colour tokens"
toc_3_id: "colour-tokens"
cur_install: ""
cur_config: " aria-current=\"page\""
cur_ref: ""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/installation/"
prev_label: "Installation"
next_href: "/docs/reference/"
next_label: "Front-matter keys"
layout: "doc"
crumb: "Configuration"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/configuration.md"
---

## Front matter

No layout contains a hard-coded sentence. Navigation labels, button text, the breadcrumb name and even the word "Copy" on code blocks are front-matter keys, so translating the theme never means editing HTML.

```yaml
nav_install: "Installation"
label_toc: "On this page"
label_copy: "Copy"
```

<div class="callout callout-caution" role="note">
<p><strong class="callout-h">Caution</strong> A key every page needs is marked required in <code>content/content.schema.toml</code>, and <code>ssg</code> names it if it is missing. Any other key a page omits renders empty rather than falling back to English, so check new pages against the <a href="/docs/reference/">front-matter reference</a>.</p>
</div>

## Adding a language

Declare the locale in `ssg.toml`:

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr", "de"]
url_prefix = "sub_path"
```

Then add `content/de/` with one file per page. Every page carries a `translation_key`, and pages sharing a key are treated as translations of each other, which is how `hreflang` alternates are emitted. The repository's validation fails the build if a key does not resolve in every declared locale.

The default locale is served from the root and every other locale from its own prefix, so `/`, `/fr/` and `/de/` are all real paths with real alternates.

## Colour tokens

Colour is declared once, as custom properties, and used nowhere else:

```css
--ink: #0c0c14;      /* body text       */
--ink-soft: #262838; /* secondary text  */
--accent: #3525a6;   /* links, buttons  */
--surface: #f6f6fb;  /* tiles and bars  */
```

Every pair is verified in CI, so changing a token to something that fails contrast fails the build. See [Accessibility](/docs/accessibility/) for the exact thresholds.
