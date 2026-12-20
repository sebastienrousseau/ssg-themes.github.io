---
name: "Enclave"
short_name: "Enclave"
title: "Threat model and vulnerability reports | Enclave"
description: "What Enclave defends against, from timing side channels to chosen-ciphertext attacks, what it does not, and how to report a vulnerability."
keywords: "security, vulnerability report, threat model, constant time"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "The Enclave security model"
lead: "A precise list of what the library defends against and what it leaves to you, plus how to report a problem."
nav_security: "true"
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
## In scope

- Timing side channels in key generation, encapsulation and decapsulation.
- Chosen-ciphertext attacks, handled by implicit rejection.
- Secrets left in memory after use.

## Out of scope

- Power analysis, fault injection and other physical attacks.
- A compromised or weak random-number generator passed in by the caller.
- FIPS 140-3 validation, which applies to a whole module, not a library.

## Reporting a vulnerability

Email security@example.com and do not open a public issue. You will receive
an acknowledgement, and a fixed release is published before the problem is
disclosed.

## Verifying a release

Every release is signed and ships with a software bill of materials. Verify
the signature before you deploy it.
