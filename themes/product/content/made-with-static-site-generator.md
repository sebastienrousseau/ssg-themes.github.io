---
name: "Tessaro"
short_name: "Tessaro"
author: "SSG Theme Suite"
date: "2026-12-20"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-product"
theme_colour: "#f5f5f7"
base_path: "/product/"
label_explore: "Aero R1"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
footer_note: "Tessaro is a fictional bicycle maker invented for this theme. Every model, price, date and specification on these pages is sample content."
cta_primary: "Pre-order"
locale_path: "/product/"
en_current: " aria-current=\"true\""
fr_current: ""
label_home: "Tessaro home"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Change colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_skip: "Skip to main content"
label_help: "Help"
label_demo_content: "Sample content for a theme demonstration."
nav_home: "Overview"
nav_specs: "Tech specs"
nav_compare: "Compare"
nav_compare_long: "Compare models"
nav_support: "Support"
nav_buy: "Pre-order"
nav_contact: "Contact the workshop"
nav_faq: "Pre-order questions"
nav_about: "About this theme"
slug_specs: "specs"
slug_compare: "compare"
slug_buy: "buy"
slug_about: "about"
slug_contact: "contact"
slug_made_with: "made-with-static-site-generator"
foot_made_with: "Made with Static Site Generator"
title: "Made with Static Site Generator | Tessaro"
description: "How the Tessaro product launch demo is built: Static Site Generator writes its static pages and Skeletonic styles the highlights, specs and buy page."
keywords: "Static Site Generator, Skeletonic CSS, product launch theme"
layout: "page"
page_kind: "ssg"
changefreq: "yearly"
translation_key: "made-with-ssg"
cur_home: ""
cur_specs: ""
cur_compare: ""
cur_support: ""
cur_buy: ""
eyebrow: "Made with Static Site Generator"
headline: "How the Tessaro demo is built"
lead: "The Tessaro demo is a set of static pages: no server, no tracking, nothing loaded from another site."
---

## Built as plain pages

Every page of this demo, from the Aero R1 overview to the pre-order form, is written in Markdown with front matter and turned into static HTML by [Static Site Generator](https://static-site-generator.com/), an open-source generator written in Rust ([source on GitHub](https://github.com/sebastienrousseau/static-site-generator)). There is no server code and no database behind the buy page: the form simply posts to the endpoint you configure.

## What the generator adds

The same build pairs each English page with its French translation and writes the language links between them, adds the structured data that describes the sample bike and its sample price, produces the sitemaps and feeds, and builds the search index behind the header's search button. It also moves scripts and styles into fingerprinted files so the pages can run under a strict content security policy.

## Styled with Skeletonic

The layout starts from [Skeletonic](https://skeletonic.com/), a small CSS framework loaded before this theme's own stylesheet. The theme then adds the product hero, the sticky highlights, the bento of specifications, the finish swatches and the buy page in its own cascade layers, so it overrides the framework wherever the two overlap.

## Checked before it ships

The gallery's gates hold these pages to WCAG AAA colour contrast and 44-pixel targets, test them at narrow widths and in both colour schemes, and fail the build if a page makes a third-party request. Browse the other themes in the [SSG themes gallery](https://themes.static-site-generator.com/).
