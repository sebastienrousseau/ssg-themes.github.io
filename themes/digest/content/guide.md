---
name: "Digest"
short_name: "Digest"
title: "API guide: hash, verify and policy presets | Digest"
description: "A guide to the Digest API: the two calls, the policy presets and builder, the outcomes a verification returns, and the errors."
keywords: "API guide, policy builder, outcomes, errors"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "API guide"
headline: "How the Digest API fits together"
lead: "The calls, presets and options you choose between."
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
licence_note: "Digest is free software under the MIT licence."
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
## The two calls

| Call | Returns |
| :--- | :--- |
| `hash(&policy, password)` | A PHC string to store |
| `verify_and_upgrade(&policy, password, &stored)` | An `Outcome` |

## Policies

`Policy::recommended()` is the default preset. `PolicyBuilder` starts from a
preset and changes one setting at a time:

```rust
use your_library::{Algorithm, Policy, PolicyBuilder};

let policy = PolicyBuilder::from(Policy::recommended())
    .algorithm(Algorithm::Bcrypt)
    .build()?;
```

## Outcomes

- `Valid { rehashed: None }`: the password matches and the hash is current.
- `Valid { rehashed: Some(new) }`: the password matches; save `new`.
- `Invalid`: the password does not match.

## Errors

Errors describe a problem with the input or the policy, never whether a
password was right. A malformed stored hash is an error, not `Invalid`.
