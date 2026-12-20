---
name: "Apex"
short_name: "AX"
title: "How Apex is built | Apex executive portfolio theme"
description: "How Apex is built: template inheritance and partials, cascade-layered colour tokens, the WCAG criteria it targets and the browsers it supports."
keywords: "apex theme architecture, template inheritance, design tokens, wcag 2.2"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "about"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
label_nav: "Primary"
label_menu: "Menu"
label_theme: "Dark theme"
nav_label_home: "Home"
nav_label_projects: "Case studies"
nav_label_frameworks: "Frameworks"
nav_label_about: "About"
nav_label_contact: "Contact"
slug_projects: "projects"
slug_frameworks: "frameworks"
slug_about: "about"
slug_contact: "contact"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
news_publication_date: "2026-08-11"
nav_about: "true"
eyebrow: "Specifications"
headline: "How Apex is put together"
lead: "A short account of the templates, the tokens, the accessibility targets and the trade-offs behind them."
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
ui_case_studies: "Case studies"
ui_frameworks: "Frameworks"
ui_specifications: "Specifications"
ui_json_feed: "JSON Feed"
ui_built_with: "Built with"
ui_static_site_generator: "Static Site Generator"
ui_built_with_2: "Built with"
ui_made_with_ssg: "Made with SSG"
ui_wcag_2_2_aa: ". WCAG 2.2 AA verified in CI."
ui_language: "Language"
locale_path: "/apex/"
base_path: "/apex/"
en_current: ' aria-current="true"'
fr_current: ""
translation_key: "about"
ui_footer_work: "Work"
ui_footer_theme: "Theme"
ui_footer_feeds: "Feeds"
ui_footer_sitemap: "Sitemap"
ui_footer_licence: "Released under the MIT licence."
label_skip: "Skip to main content"
---

## Template architecture

Every layout in `_layouts/` inherits from one document shell:

- `base.html` holds the `<head>`, the skip link and a `main` block.
- Each page layout opens with `{{#extends "base"}}` and fills that block.
- `header.html` and `footer.html` are partials, pulled in with
  `{{> header}}` and `{{> footer}}`.

Page copy is the Markdown body of each file in `content/`, injected with
`{{!content}}`. The `!` marks the unescaped form; plain `{{content}}` would
print the rendered HTML as visible text.

## Design tokens

Colour, type scale and spacing are custom properties inside
`@layer tokens`. The stylesheet declares its layer order once (reset,
tokens, base, layout, components, utilities), so a site can override any
component from its own stylesheet without `!important`.

Dark mode is written three times on purpose: on `:root` for the light
default, inside `prefers-color-scheme: dark` guarded by
`:root:not([data-theme="light"])`, and on `:root[data-theme="dark"]`.
That covers the three states a visitor can be in: explicit light, explicit
dark, and following the system.

## Accessibility

| Criterion | Level | How it is met |
| --- | --- | --- |
| 1.4.3 / 1.4.6 Contrast | AA / AAA | Token pairs gated at 7:1 for text |
| 1.4.10 Reflow | AA | Auto-fit grids; no horizontal scroll at 320px |
| 1.4.11 Non-text contrast | AA | Borders and focus ring gated at 3:1 |
| 2.1.1 Keyboard | A | Every control is a real button or link |
| 2.4.5 Multiple ways | AA | Navigation, footer links, search and sitemap |
| 2.4.7 / 2.4.13 Focus | AA / AAA | 3px `:focus-visible` outline with offset |
| 2.3.3 Animation | AAA | Global `prefers-reduced-motion` block |
| 2.5.8 Target size | AA | Buttons and links are at least 44px tall |

## Browser support

Apex relies on cascade layers, container queries and `:focus-visible`,
so it targets Chrome 111+, Firefox 128+ and Safari 16.4+. Older browsers
get a readable document in normal flow, because nothing on the page
depends on absolute positioning.
