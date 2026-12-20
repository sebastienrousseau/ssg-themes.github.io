---
name: "Science"
short_name: "Science"
title: "API guide: constructors, methods, backends | Science"
description: "How Science's API fits together: the three constructors, the drawing methods on Random, each backend and the build features that turn them on."
keywords: "API guide, random methods, build features, backends"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "API guide"
headline: "Constructors, methods and backends"
lead: "The constructors, methods and features you choose between, with the full reference linked at the end."
nav_docs: "true"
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
## Constructors

| Constructor | Backend | Seed |
| :--- | :--- | :--- |
| `Random::new()` | Xoshiro256++ | The operating system |
| `Random::from_u64_seed(u64)` | Xoshiro256++ | Yours |
| `Random::new_secure()` | ChaCha20 | The operating system |

## Methods

- Numbers: `int`, `uint`, `double`, `float`, `bool`.
- Collections: `choose`, `shuffle`, `sample`.
- Bytes and text: `fill_bytes`, `base64_token`.
- Distributions, in `dist`: `Uniform`, `Normal`, `Exponential`, `Poisson`,
  each drawn with `sample(&mut rng)`.
- Quasi-random points, in `quasi`: `Halton`, `Sobol`, `VanDerCorput`.

The [methods page](/methods/) gives the algorithm behind each one.

## Build features

| Feature | Default | What it adds |
| :--- | :--- | :--- |
| `std` | Yes | Seeding from the operating system |
| `serde` | No | Snapshots of generator state |
| `pcg` | No | The PCG backends |
| `crypto` | No | The ChaCha20 backend |
| `quasirandom` | No | Halton, Sobol and Van der Corput sequences |

## Where is the full reference?

In the [API reference](https://example.com/your-library/api/).
