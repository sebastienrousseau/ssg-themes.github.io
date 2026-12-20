---
name: "Enclave"
short_name: "Enclave"
title: "Timing ML-KEM and testing constant time | Enclave"
description: "How to time Enclave's ML-KEM key generation, encapsulation and decapsulation on your own hardware, and how the constant-time test works."
keywords: "benchmarks, performance, constant time"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "Speed and timing leaks in Enclave"
lead: "Two questions about time: how fast each operation runs on your machine, and whether its duration reveals anything secret."
nav_docs: "true"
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
## Which operations are timed?

Key generation, encapsulation and decapsulation, for ML-KEM-512, ML-KEM-768
and ML-KEM-1024.

## Running the benchmarks

```sh
cargo bench
```

The results are written as an HTML report. Turn off CPU frequency scaling
and close other programs, or the variance will hide real differences.

## Testing for timing leaks

A separate statistical test runs decapsulation on valid ciphertexts and on
tampered ones, then compares the two timing distributions. If they differ,
the test fails, because an attacker could tell the two cases apart.

## Why no figures here?

Speed depends on the processor and compiler. Publish the numbers from the
hardware you deploy on, not from someone else's.
