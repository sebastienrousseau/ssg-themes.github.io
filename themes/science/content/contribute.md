---
name: "Science"
short_name: "Science"
title: "Contributing backends and distributions | Science"
description: "How to contribute to Science: proposing a backend or distribution, the statistical and reproducibility checks, commit style and the licence."
keywords: "contribute, pull request, open source"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contributing"
headline: "Add to Science"
lead: "New distributions, backends, documentation and bug fixes are welcome, with a few checks that keep sequences stable."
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
## Propose it first

A new backend or distribution needs an issue before any code. Say which
paper or reference implementation it follows, so reviewers can compare the
output.

## What a pull request must pass

1. Formatting and the linter report nothing.
2. Unit tests and documentation examples pass.
3. A new backend passes the statistical test batteries.
4. Known-seed tests show that existing seeded sequences are unchanged, or
   the change is marked as breaking.
5. Public items carry documentation.

## Commit style

Conventional Commits, such as `feat(dist): add a gamma distribution`, with
an imperative subject of at most 50 characters.

## Licence

Everything in Science, contributions included, is under the MIT licence.
