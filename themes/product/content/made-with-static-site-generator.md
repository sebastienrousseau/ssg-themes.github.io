---
name: "Product"
short_name: "Product"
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
footer_note: "Product is a fictional bicycle maker invented for this theme. Every model, price, date and specification on these pages is sample content."
cta_primary: "Pre-order"
locale_path: "/product/"
en_current: " aria-current=\"true\""
fr_current: ""
label_home: "Product home"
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
title: "Made with Static Site Generator | Product"
description: "How the Product launch demo is built: Static Site Generator writes its static pages and Skeletonic styles the highlights, specs and buy page."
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
headline: "How the Product demo is built"
lead: "The Product demo is a set of static pages. This page shows how they are made: no server, no tracking and nothing loaded from another site."
---

## Built as plain pages

Every page of this demo starts as a Markdown file, from the Aero R1 overview to the pre-order form. [Static Site Generator](https://static-site-generator.com/) turns those files into static HTML. It is an open-source generator written in Rust ([source on GitHub](https://github.com/sebastienrousseau/static-site-generator)).

No server code or database sits behind the buy page. The form simply posts to the address you set.

## What the generator adds

The same build does more than write pages:

- it pairs each English page with its French twin and links the two;
- it adds structured data for the sample bike and its sample price;
- it writes the sitemaps and feeds;
- it builds the index behind the search button in the header.

It also moves scripts and styles into their own files. That lets the pages run under a strict content security policy, a browser rule that blocks code from unknown places.

## Styled with Skeletonic

The layout starts from [Skeletonic](https://skeletonic.com/), a small CSS framework. The theme's own stylesheet loads after it.

The theme then adds the product hero, the sticky highlights, the grid of specs, the finish swatches and the buy page. Where the two overlap, the theme wins.

## Checked before it ships

The gallery's checks hold these pages to WCAG AAA colour contrast and 44-pixel targets. They test each page at narrow widths and in light and dark modes. The build fails if a page calls another site.

Browse the other themes in the [SSG themes gallery](https://themes.static-site-generator.com/).
