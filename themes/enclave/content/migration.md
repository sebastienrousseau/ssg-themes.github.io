---
name: "Enclave"
short_name: "Enclave"
title: "Upgrading and switching ML-KEM libraries | Enclave"
description: "What changes from Enclave 1.0 to 1.1, and how to move from another ML-KEM library while keeping keys and ciphertexts that follow FIPS 203."
keywords: "migration, upgrade, breaking changes"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Upgrading to a new Enclave release"
lead: "Key and ciphertext encodings stay fixed by FIPS 203, so upgrades change code, never stored keys."
nav_migration: "true"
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
## From 1.0 to 1.1

No code changes are needed. ML-KEM-1024 is now available, and decapsulation
keys print as `[REDACTED]` in debug output. If a test compared that output,
update the test.

## From another ML-KEM library

Keys and ciphertexts use the FIPS 203 encodings, so existing keys can be
loaded as they are. Map the three calls:

| Operation | Enclave |
| :--- | :--- |
| Key generation | `generate` |
| Encapsulation | `encapsulate` |
| Decapsulation | `decapsulate` |

Check that the other library's output matched the FIPS 203 test vectors
before you rely on its stored keys.

## Before each upgrade

Read the [release history](/changelog/) for every version between yours
and the new one.
