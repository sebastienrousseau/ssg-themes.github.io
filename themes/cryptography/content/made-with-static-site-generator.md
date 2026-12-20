---
name: "Lattis"
short_name: "Lattis"
title: "Made with Static Site Generator | Lattis"
description: "Lattis's docs and contact form are rendered by Static Site Generator and styled with Skeletonic, under a strict CSP with Subresource Integrity on each asset."
keywords: "static site generator, skeletonic, subresource integrity, colophon"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "made-with-static-site-generator"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "How the Lattis site is made"
lead: "A cryptography library's site should not load code it cannot vouch for. This one is static, pinned and checked."
brand_name: "Lattis"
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
licence_note: "Lattis is free software under the MIT licence."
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

## The tooling

Pages are Markdown files rendered by
[Static Site Generator](https://static-site-generator.com/) (SSG), an
open-source generator written in Rust, using the Cryptography theme. Its
source and releases are on
[GitHub](https://github.com/sebastienrousseau/static-site-generator).
Continuous integration builds and deploys each change; built files are not
kept in the repository.

## The styling

Under the theme's own palette, the grid, buttons and form controls come
from [Skeletonic](https://skeletonic.com/), a CSS framework served from
this site like every other file.

## What protects the pages

Every script and stylesheet the site loads carries a Subresource Integrity
hash, and a content security policy limits where resources may come from.
The build fails if a hash does not match its file.

## Other checks

The build also checks colour contrast, structured data, links, metadata and
accessibility with the generator's quality gate and audit. A failed check
blocks the deploy.

## Reusing the theme

Lattis is part of the
[SSG themes gallery](https://themes.static-site-generator.com/). Replace the
sample library with your own to use it.
