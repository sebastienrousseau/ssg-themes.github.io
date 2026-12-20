---
name: "Enclave"
short_name: "Enclave"
title: "Run a first ML-KEM key exchange in Rust | Enclave"
description: "Add Enclave to a Rust project, generate an ML-KEM-768 key pair, encapsulate a secret and check that both sides hold the same 32 bytes."
keywords: "getting started, ML-KEM, rust, key exchange"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "Your first key exchange"
lead: "From an empty project to a shared secret in a few minutes."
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
## What do I need?

A recent stable Rust toolchain and Cargo.

## How do I add it?

```sh
cargo add your-library
```

## How do I agree on a shared secret?

```rust
use your_library::{KemCore, MlKem768};

fn main() -> Result<(), your_library::Error> {
    let mut rng = your_library::os_rng();
    let (dk, ek) = MlKem768::generate(&mut rng)?;
    let (ct, ss_sender) = ek.encapsulate(&mut rng)?;
    let ss_receiver = dk.decapsulate(&ct);
    assert_eq!(ss_sender, ss_receiver);
    Ok(())
}
```

The receiver keeps `dk` and publishes `ek`. The sender sends `ct`, and both
sides now hold the same 32-byte secret.

## Where next?

The [API guide](/guide/) covers the types and build features, and the
[security page](/security/) what the library defends against.
