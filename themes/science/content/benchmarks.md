---
name: "Science"
short_name: "Science"
title: "Timing each random-number backend | Science"
description: "How to time Science's Xoshiro256++, PCG and ChaCha20 backends on your own hardware, and why statistical tests matter as much as speed."
keywords: "benchmarks, performance, random number generator speed"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "Timing Science's backends"
lead: "Each backend trades speed, state size and security differently, so time them on the hardware you will ship to."
nav_benchmarks: "true"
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
## What do the benchmarks draw?

Integers in a range, floats in [0, 1) and blocks of random bytes, once for
each backend: Xoshiro256++, PCG32, PCG64 and ChaCha20.

## How do I run them?

```sh
cargo bench --all-features
```

`--all-features` builds the optional backends so they can be timed side by
side. Keep the machine idle while they run.

## Is the fastest backend the best one?

Not on its own. The test suite feeds each backend's output to standard
statistical test batteries, and a backend that fails one is not released.
For secrets, only ChaCha20 is suitable, whatever its speed.

## How should I report the numbers?

As a table with its method beside it. The figures below are sample data
that show the format; they are not measurements, and only the ones from
your own machine mean anything.

| Generator | Time to draw 10⁸ doubles (ms, sample) |
| :--- | ---: |
| Xoshiro256++ | 210 |
| PCG64 | 240 |
| PCG32 | 280 |
| ChaCha20 | 610 |

Report these four facts with every table:

- **Machine:** processor model, core count and memory.
- **Toolchain:** `rustc --version` and the build profile.
- **Command:** the exact `cargo bench` line, with its features.
- **Date:** when you ran it, since toolchains change.
