---
name: "Science"
short_name: "Science"
title: "Made with Static Site Generator | Science"
description: "Science's plotted figure, MathML methods and BibTeX block are rendered by Static Site Generator and typeset on Skeletonic, checked before each deploy."
keywords: "static site generator, skeletonic, scientific library, colophon"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "made-with-static-site-generator"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "Behind the Science website"
lead: "Plain Markdown pages, one generator, and an automated gate between a change and the live site."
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

## From Markdown to pages

Each page starts as a Markdown file. [Static Site Generator](https://static-site-generator.com/)
(SSG), a free generator written in Rust, renders it with the Science theme.
A continuous-integration job builds and publishes the result, and the
output folder is never committed to the repository. The generator's own
code is in [its GitHub repository](https://github.com/sebastienrousseau/static-site-generator).

## Figures, maths and layout

The methods use MathML, which browsers render natively, and the home
figure and notebook cells are plain HTML and SVG. The grid and type scale
underneath come from [Skeletonic](https://skeletonic.com/), a lean CSS
framework that the Science theme extends.

## The gate before publishing

First the theme's colour contrast is checked. Then the generator's own
quality gate and audit look at structured data, links, page metadata,
accessibility, the content security policy and Subresource Integrity
hashes. A single failure keeps the old site online.

## Using Science for another project

The theme is free to reuse: find it in the
[SSG themes gallery](https://themes.static-site-generator.com/) and swap the
sample library for yours.
