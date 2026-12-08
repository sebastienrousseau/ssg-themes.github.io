---
name: "Your library"
short_name: "Your library"
title: "Features | Your library"
description: "What Your library does: ML-KEM key encapsulation, known-answer tests, constant-time arithmetic, no unsafe code, secret handling, WebAssembly and no_std."
keywords: "ML-KEM, FIPS 203, constant time, no_std, WebAssembly"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What Your library does"
lead: "Each section below is one property of the library, with the way it is checked."
nav_features: "true"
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
## ML-KEM key encapsulation

ML-KEM-512, ML-KEM-768 and ML-KEM-1024 each implement one `KemCore` trait,
so code written for one parameter set works with the others. Keys and
ciphertexts are distinct types, so a ciphertext cannot be passed where a key
is expected.

## Known-answer tests

Key generation, encapsulation and decapsulation are compared byte for byte
with the test vectors published for FIPS 203, for all three parameter sets,
on every change.

## Constant-time arithmetic

No branch, table lookup, division or remainder depends on a secret value. A
check in continuous integration fails the build if one is introduced.

## No unsafe code

The library compiles with `#![forbid(unsafe_code)]`, which no attribute
further down can lift.

## Secrets wiped on drop

Decapsulation keys and shared secrets cannot be copied, are overwritten when
they are dropped, and print as `[REDACTED]` in logs and panics.

## WebAssembly and no_std

With default features turned off, the core builds without the standard
library. A separate bindings crate wraps ML-KEM-768 for browsers and
JavaScript runtimes.
