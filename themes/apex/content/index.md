---
name: "Apex"
short_name: "AX"
title: "Apex | Executive portfolio theme for SSG"
description: "Apex is a portfolio theme for consultants, directors and advisors: a photo-led hero, a metric grid with a source under every figure, and an enquiry form."
keywords: "executive portfolio theme, consulting website, ssg theme, accessible portfolio"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "index"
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
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
news_publication_date: "2026-08-11"
nav_home: "true"
hero_alt: "A laptop on a wooden desk showing a report, with hands resting on the keyboard."
eyebrow: "Executive portfolio"
headline: "A portfolio theme that earns its accessibility claim"
lead: "Apex is built for consultants, directors and advisors who need a fast, credible site without a build toolchain. Every accessibility and performance claim it makes is checked by a gate in CI."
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
ape_view_case_studies: "View case studies"
ape_download_zip: "Download .zip"
ape_download_tar_gz: "Download .tar.gz"
ape_measured_not_asserted: "Measured, not asserted"
ape_every_figure_below_is: "Every figure below is produced by a CI gate on each commit. Nothing here is a static badge."
ape_wcag_2_2_conformance: "WCAG 2.2 conformance"
ape_verified_by_axe_core: "Verified by axe-core and"
ape_third_party_requests: "Third-party requests"
ape_no_cdn_no_webfont: "No CDN, no webfont host, no analytics. Everything ships from your own origin."
ape_lt_7_nbsp_kb: "&lt;20&nbsp;KB"
ape_heaviest_page_compressed: "Heaviest page, compressed"
ape_html_plus_the_fingerprinted: "HTML plus the fingerprinted CSS and JS it references, held under that budget on every build by"
ape_cumulative_layout_shift: "Cumulative layout shift"
ape_every_image_carries_intrinsic: "Every image carries intrinsic dimensions; no late-loading webfont reflows the page."
ape_about_this_theme: "About this theme"
translation_key: "home"
ui_footer_work: "Work"
ui_footer_theme: "Theme"
ui_footer_feeds: "Feeds"
ui_footer_sitemap: "Sitemap"
ui_footer_licence: "Released under the MIT licence."
ape_tokens_aaa: "Colour tokens additionally clear AAA 7:1 for text."
label_skip: "Skip to main content"
---

## What you get

Apex ships five page types (home, case studies, frameworks, about and
contact) that share a single `base.html` through template inheritance. The
header, footer and navigation live in partials, so changing a menu item is
one edit in one file rather than a find-and-replace across layouts.

The colour system is defined once as custom properties and re-checked on
every commit by `scripts/contrast.py`. Text pairs clear WCAG 1.4.6 at 7:1,
the AAA threshold, and borders and the focus ring clear 1.4.11 at 3:1.
Change a token and the gate tells you whether you have broken a pair.

## What it deliberately leaves out

There is no CDN, no webfont host, no analytics snippet and no cookie
banner, because there is nothing to consent to. The type stack resolves to
fonts already on the device, so no late webfont reflows the page.

Search comes from SSG itself. The generator places its search button in
the header slot and opens results in a dialog with a polite live region;
the theme only restyles it to match the palette.

## Making it yours

Start with `_layouts/styles.css`. The `@layer tokens` block at the top
holds the colours, type scale and spacing: change `--accent`, run
`make check`, and the contrast gate confirms the new value still passes
before you publish.
