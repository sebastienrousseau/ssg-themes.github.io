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
product_description: "A sample post-quantum cryptography library implementing ML-KEM (FIPS 203) key encapsulation."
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
nav_feature_1_anchor: "ml-kem-key-encapsulation"
nav_feature_1_title: "ML-KEM"
nav_feature_1_desc: "Three parameter sets behind one trait."
nav_feature_2_anchor: "known-answer-tests"
nav_feature_2_title: "Known-answer tests"
nav_feature_2_desc: "Checked against the published test vectors."
nav_feature_3_anchor: "constant-time-arithmetic"
nav_feature_3_title: "Timing side channels"
nav_feature_3_desc: "No branches or division on secret values."
nav_feature_4_anchor: "webassembly-and-no-std"
nav_feature_4_title: "WebAssembly"
nav_feature_4_desc: "Bindings for browsers and JavaScript runtimes."
nav_start_desc: "Add the library and run a first key exchange."
nav_guide_desc: "Types, parameter sets and build features."
nav_migration_desc: "Upgrade between versions of the library."
nav_performance_desc: "How to measure timings on your hardware."
footer_feature_1_anchor: "ml-kem-key-encapsulation"
footer_feature_1_label: "ML-KEM"
footer_feature_2_anchor: "known-answer-tests"
footer_feature_2_label: "Known-answer tests"
footer_feature_3_anchor: "constant-time-arithmetic"
footer_feature_3_label: "Timing side channels"
footer_feature_4_anchor: "no-unsafe-code"
footer_feature_4_label: "No unsafe code"
footer_feature_5_anchor: "secrets-wiped-on-drop"
footer_feature_5_label: "Secrets wiped on drop"
footer_feature_6_anchor: "webassembly-and-no-std"
footer_feature_6_label: "WebAssembly"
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
