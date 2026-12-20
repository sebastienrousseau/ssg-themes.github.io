---
name: "Enclave"
short_name: "Enclave"
title: "API guide: parameter sets, types, features | Enclave"
description: "How Enclave's API fits together: the three ML-KEM parameter sets and their sizes, the key and ciphertext types, and the build features."
keywords: "API guide, ML-KEM parameter sets, build features"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "guide"
schema: "page"
changefreq: "monthly"
eyebrow: "API guide"
headline: "Parameter sets, key types and build features"
lead: "The types and options you choose between, with the full reference linked at the end."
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
## Parameter sets

| Parameter set | Category | Public key | Secret key | Ciphertext |
| :--- | :--- | ---: | ---: | ---: |
| ML-KEM-512 | 1 | 800 | 1,632 | 768 |
| ML-KEM-768 | 3 | 1,184 | 2,400 | 1,088 |
| ML-KEM-1024 | 5 | 1,568 | 3,168 | 1,568 |

Sizes are in bytes, as FIPS 203 defines them. The shared secret is always
32 bytes.

## Types

`generate` returns a decapsulation key and an encapsulation key.
`encapsulate` returns a ciphertext and a shared secret. `decapsulate` always
returns a shared secret: a tampered ciphertext yields an unrelated one, as
FIPS 203 requires.

## Build features

| Feature | Default | What it adds |
| :--- | :--- | :--- |
| `std` | Yes | Standard-library error types and an OS random source |
| `alloc` | Yes | Heap-backed key encodings |
| `serde` | No | Serialisation of public keys and ciphertexts |

## Where is the full reference?

In the [API reference](https://example.com/your-library/api/).
