---
name: "Your library"
short_name: "Your library"
title: "Getting started | Your library"
description: "Add Your library to a project, hash a password under the recommended policy, verify it and save the upgraded hash."
keywords: "getting started, install, hash a password"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "Your first stored password"
lead: "From an empty project to a hash you can store and verify, in one file."
nav_docs: "true"
brand_badge: "1.0"
cta_label: "Get the library"
footer_note: "Password hashing that upgrades old hashes as users sign in."
foot_feature_1_anchor: "hash-and-verify-with-one-policy"
foot_feature_1_label: "One policy"
foot_feature_2_anchor: "rehash-on-sign-in"
foot_feature_2_label: "Rehash on sign-in"
foot_feature_3_anchor: "several-algorithms"
foot_feature_3_label: "Algorithms"
foot_feature_4_anchor: "an-optional-pepper"
foot_feature_4_label: "Pepper"
foot_feature_5_anchor: "a-compliance-mode"
foot_feature_5_label: "Compliance mode"
foot_feature_6_anchor: "a-command-line-tool"
foot_feature_6_label: "Command-line tool"
api_docs_url: "https://example.com/docs/your-library/"
api_docs_label: "API reference"
registry_url: "https://example.com/packages/your-library/"
registry_label: "Package registry"
repo_url: "https://example.com/your-library/source/"
repo_label: "Source code"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "The maintainers"
licence_note: "Your library is free software under the MIT licence."
footer_made_in: "Sample content for the Digest theme."
form_origin: "https://example.com"
software_id: "library"
software_description: "A password hashing library: several algorithms behind one policy, rehash on sign-in, an optional pepper and a compliance mode."
software_os: "Linux, macOS, Windows"
software_language: "Rust"
software_license: "\"https://opensource.org/licenses/MIT\""
author_name: "The maintainers"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
---
## Install

```sh
cargo add your-library
```

## Hash a password

```rust
use your_library::{hash, Policy};

let policy = Policy::recommended();
let stored = hash(&policy, "correct horse battery staple")?;
```

Store `stored` as text. It carries the algorithm, parameters and salt.

## Verify and upgrade

```rust
use your_library::{verify_and_upgrade, Outcome};

match verify_and_upgrade(&policy, input, &stored)? {
    Outcome::Valid { rehashed: Some(new) } => save(new),
    Outcome::Valid { rehashed: None } => {}
    Outcome::Invalid => deny(),
}
```

## Next steps

Read the [API guide](/guide/), then [calibrate the cost](/benchmarks/) for your
hardware.
