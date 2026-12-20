---
name: "Enclave"
short_name: "Enclave"
title: "Accessibility of the cryptography site | Enclave"
description: "How the Enclave site is built and tested for accessibility, including its parameter-set table and key-exchange example, and how to report a barrier."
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
headline: "Accessibility on the Enclave site"
lead: "Security documentation has to be readable by everyone who deploys it. The site targets WCAG 2.2 AA, with AAA contrast."
brand_name: "Enclave"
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
licence_note: "Enclave is free software under the MIT licence."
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
## How the content is presented

- The parameter-set table in the [API guide](/guide/), with key and
  ciphertext sizes in bytes, is marked up with header cells, so each size is
  announced with its parameter set and column.
- The key-exchange example on the [getting-started page](/getting-started/)
  is selectable text, not a picture, so it can be copied, enlarged or read
  aloud.
- The threat model on the [security page](/security/) is written as plain
  lists under question headings, in a strict heading order.

## How the pages behave

- A skip link bypasses the menu, and the menu itself opens from the
  keyboard; its links work without JavaScript.
- Text and controls reach the AAA contrast ratios in light and dark mode,
  and targets are at least 44 by 44 CSS pixels.
- Pages reflow at 320 CSS pixels without horizontal scrolling.

## How it is verified

The theme gallery's build checks contrast, target size, heading order,
landmarks, reflow and accessible names on every page, and stops if any
check fails.

## Reporting a barrier

Write through the [contact page](/contact/) or to hello@example.com, naming
the page and the problem. You will receive a reply.
