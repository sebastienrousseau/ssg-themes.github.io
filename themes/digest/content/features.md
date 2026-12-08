---
name: "Your library"
short_name: "Your library"
title: "Features | Your library"
description: "Your library hashes and verifies under one policy, rehashes on sign-in, and offers several algorithms, an optional pepper and a compliance mode."
keywords: "features, password policy, rehash on sign-in, pepper, compliance mode"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What the library does, and where it stops"
lead: "Each section says what the feature is and how to turn it on."
nav_features: "true"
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
## Hash and verify with one policy

A policy says which algorithm new hashes use and with which parameters. Start
from a preset, or build one:

```rust
use your_library::{hash, Policy};

let policy = Policy::recommended();
let stored = hash(&policy, "correct horse battery staple")?;
// $argon2id$v=19$...
```

Hashes are stored as PHC strings. Salts come from the operating system's
random-number generator.

## Rehash on sign-in

`verify_and_upgrade` checks a password and, when the stored hash was made with
weaker parameters or another algorithm, returns a new hash to save.

## Several algorithms

| Algorithm | Use it for |
| :--- | :--- |
| Argon2id | New hashes |
| bcrypt | Verifying existing hashes |
| scrypt | Verifying existing hashes |
| PBKDF2 | Standards that require it |

## An optional pepper

Give the policy a pepper key and every hash is keyed with HMAC-SHA-256 before
it is stored. Keys are numbered, so you can rotate them.

## A compliance mode

A strict policy hashes only with approved algorithms, and refuses to hash at all
when the build cannot provide one.

## Safety rails

- Over-long input is rejected, not truncated.
- Comparisons run in constant time.
- Secrets are wiped from memory when dropped.

## A command-line tool

```sh
your-library hash
your-library verify '$argon2id$v=19$...'
your-library calibrate --target-ms 250
```
