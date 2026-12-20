---
name: "Enclave"
short_name: "Enclave"
title: "Contributing to a cryptography library | Enclave"
description: "How to contribute to Enclave: why changes to arithmetic need discussion first, the known-answer and constant-time checks, commits and licence."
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
headline: "Contributing to Enclave"
lead: "Documentation, tests and bindings are the easiest places to start. Changes to the arithmetic get the closest review."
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
## Talk to us before touching the arithmetic

Any change to polynomial arithmetic, sampling or decapsulation needs an
issue first. Explain why it is needed and how it keeps every operation on
secrets free of secret-dependent branches.

## Checks every pull request passes

1. Formatting and the linter are clean.
2. The FIPS 203 known-answer tests pass for all three parameter sets.
3. The constant-time check in continuous integration passes.
4. The crate still compiles with `#![forbid(unsafe_code)]`.
5. New behaviour comes with a test, and public items with documentation.

## Commits

Use Conventional Commits, for example `fix(kem): reject short ciphertexts`,
with an imperative subject of 50 characters or fewer.

## Licence

Enclave is under the MIT licence, and contributions are accepted on the
same terms.
