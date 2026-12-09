---
name: "Your library"
short_name: "Your library"
title: "Accessibility statement | Your library"
description: "How this site is built and checked for accessibility, and how to report a barrier."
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
headline: "Accessibility statement"
lead: "This site aims to meet WCAG 2.2 at level AA, and AAA for contrast."
brand_name: "Your library"
brand_id: "your-library"
product_description: "A sample random-number library: a fast default generator, optional alternative and cryptographically secure backends, distributions and quasi-random sequences."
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
licence_note: "Your library is free software under the MIT licence."
form_origin: "https://example.com"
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
---
## How is the site built for accessibility?

- Every page has a skip link, one main landmark and a logical heading order.
- The menu and its panels are buttons that work from the keyboard, and the
  links behind them work without JavaScript.
- Text and controls meet the AAA contrast ratios in light and dark mode.
- Touch targets are at least 44 by 44 CSS pixels.
- The layout reflows down to 320 CSS pixels without horizontal scrolling.

## How is it checked?

Each build runs automated accessibility checks on every page, and the
generator's own audit reports any issue it finds.

## How do I report a barrier?

Use the [contact page](/contact/) or write to hello@example.com. Say which
page and what got in the way; you will get a reply.
