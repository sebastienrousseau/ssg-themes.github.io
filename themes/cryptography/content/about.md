---
name: "Enclave"
short_name: "Enclave"
title: "Who maintains the cryptography library | Enclave"
description: "Who writes Enclave, the sample ML-KEM library for Rust, how its releases are versioned, and where its source and API reference are published."
keywords: "about, cryptography library, maintainers"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "About"
headline: "Who stands behind Enclave"
lead: "A post-quantum cryptography library whose code, test vectors and review history are all public."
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
## The maintainers

Enclave is reviewed and released by the maintainers at Example Co, a
fictional company standing in for a real team in this sample. Changes from
outside contributors go through the same review, and every merged author is
credited in the repository.

## What is public

| Item | Where |
| :--- | :--- |
| Source code (Rust, MIT licence) | [Enclave source repository](https://example.com/your-library/source/) |
| Type and function documentation | [Enclave API reference](https://example.com/your-library/api/) |
| Threat model and report address | The [security page](/security/) |
| General questions | The [contact page](/contact/) |

## Versions and key formats

Enclave uses Semantic Versioning. Key and ciphertext encodings follow FIPS
203 and do not change between releases. Every change to the API is listed in
the [changelog](/changelog/), and upgrade steps are in the
[migration guide](/migration/).
