---
name: "Science"
short_name: "Science"
title: "Who maintains the random-number library | Science"
description: "Who writes Science, the sample random-number library for Rust, how its versions treat seeded sequences and where to find its source."
keywords: "about, random-number library, maintainers"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "About"
headline: "The people and promises behind Science"
lead: "A random-number library for Rust, maintained in the open, with a versioning rule written around reproducible sequences."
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
## Who maintains Science?

The maintainers at Example Co, a fictional company that stands in for a
real team in this sample, review and release Science. Outside contributors
add backends, distributions and fixes, and the repository lists each of
them.

## Where can I find things?

- The code, written in Rust and released under the MIT licence, is in the
  [Science source repository](https://example.com/your-library/source/).
- Every public type and method is described in the
  [Science API reference](https://example.com/your-library/api/).
- Questions go through the [contact page](/contact/); weaknesses in the
  secure backend go through the [security page](/security/).

## What does a version number promise?

Science follows Semantic Versioning, with one extra rule: any change to the
numbers a seeded generator returns is listed in the [changelog](/changelog/)
and explained in the [migration guide](/migration/), even when the API stays
the same. Saved test expectations then never break without warning.
