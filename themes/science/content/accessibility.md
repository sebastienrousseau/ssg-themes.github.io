---
name: "Science"
short_name: "Science"
title: "Accessibility of the random-number site | Science"
description: "How the Science site is built and tested for accessibility, from its backend and constructor tables to the menu, and how to tell us about a barrier."
keywords: "accessibility, wcag, accessibility statement"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "accessibility"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibility"
headline: "Reading the Science site without barriers"
lead: "Every page aims at WCAG 2.2 level AA, and the colours reach AAA contrast in light and dark mode alike."
brand_name: "Science"
brand_id: "your-library"
product_description: "A sample library for random sampling in scientific Rust: seeded generators, probability distributions and quasi-random sequences, plus an optional secure backend."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Source code"
package_url: "https://example.com/your-library/download/"
package_label: "Download"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "API reference"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Science is free software under the MIT licence."
form_origin: "https://example.com"
nav_science: "true"
version_label: "v1.1.0"
nav_feature_1_anchor: "a-fast-default-generator"
nav_feature_1_title: "A fast default"
nav_feature_1_desc: "Small state, seeded from the operating system."
nav_feature_2_anchor: "choosing-a-backend"
nav_feature_2_title: "Several backends"
nav_feature_2_desc: "Fast, small or cryptographically secure."
nav_feature_3_anchor: "reproducible-sequences"
nav_feature_3_title: "Reproducible sequences"
nav_feature_3_desc: "Seeds, snapshots and split streams."
nav_feature_4_anchor: "no-std-and-webassembly"
nav_feature_4_title: "no_std and WebAssembly"
nav_feature_4_desc: "Embedded and wasm32 builds checked in CI."
nav_start_desc: "Add the library and draw a first number."
nav_guide_desc: "Methods, backends and build features."
nav_migration_desc: "Move over from another random-number library."
nav_performance_desc: "How to time each backend on your hardware."
footer_feature_1_anchor: "a-fast-default-generator"
footer_feature_1_label: "Default generator"
footer_feature_2_anchor: "choosing-a-backend"
footer_feature_2_label: "Backends"
footer_feature_3_anchor: "distributions"
footer_feature_3_label: "Distributions"
footer_feature_4_anchor: "reproducible-sequences"
footer_feature_4_label: "Reproducible sequences"
footer_feature_5_anchor: "quasi-random-sequences"
footer_feature_5_label: "Quasi-random sequences"
footer_feature_6_anchor: "no-std-and-webassembly"
footer_feature_6_label: "no_std and WebAssembly"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
## What is built in?

- The backend comparison on the [features page](/features/) and the
  constructor table in the [API guide](/documentation/) use table header
  cells, so assistive technology reads each value with its column name.
- The dice-roll example on the [getting-started page](/getting-started/) is
  plain text in a code block that you can select, copy and zoom.
- Keyboard users can jump straight to the content with the skip link, open
  the menu without a mouse, and follow its links even when JavaScript is off.
- Headings follow a strict order inside one main landmark per page.
- Colours pass AAA contrast ratios in both modes, and tap targets measure at
  least 44 by 44 CSS pixels.
- At 320 CSS pixels wide, the content reflows into one column with no
  horizontal scrolling.

## How do we know?

The theme gallery's build tests each page for contrast, target size, heading
order, landmarks, reflow and accessible names. The build fails if any test
fails.

## Tell us about a barrier

Use the [contact page](/contact/) or email hello@example.com with the page
address and what went wrong. Someone will reply.
