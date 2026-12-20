---
name: "Science"
short_name: "Science"
title: "Generators, backends and distributions | Science"
description: "What Science does: a fast default generator, PCG and ChaCha20 backends, seeded sequences, distributions, quasi-random sequences and no_std builds."
keywords: "random number generator, backends, distributions, quasi-random, no_std"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What Science does"
lead: "Each section below is one part of the library and when to use it."
nav_features: "true"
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
## A fast default generator

`Random::new()` seeds a Xoshiro256++ generator, 32 bytes of state, from the
operating system. Bounded integers use rejection sampling, so they are
unbiased, and floats use every bit of the mantissa.

## Choosing a backend

| Backend | Feature | State | Use it for |
| :--- | :--- | ---: | :--- |
| Xoshiro256++ | default | 32 B | Simulations, games, sampling, tests |
| PCG32, PCG64 | `pcg` | 16 B, 32 B | Tight memory |
| ChaCha20 | `crypto` | larger | Tokens, keys, anything secret |

## Distributions

Uniform, normal, exponential and Poisson distributions are built in. The
`Distribution` trait lets you add your own.

## Reproducible sequences

Seed a generator with `from_u64_seed` and it yields the same sequence on
every run and platform. Snapshot its state with serde, or split off an
independent stream for another thread.

## Quasi-random sequences

Halton, Sobol and Van der Corput sequences fill a space more evenly than
random points, which speeds up Monte Carlo integration.

## no_std and WebAssembly

With default features turned off, the core builds without the standard
library or an allocator, for embedded targets and wasm32.
