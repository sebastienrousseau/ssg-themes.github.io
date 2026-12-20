---
name: "Digest"
short_name: "Digest"
title: "Changelog: Digest release notes | Digest"
description: "What changed in each release of Digest, the sample password hashing library: what was added, changed and fixed, version by version."
keywords: "changelog, release notes"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "Digest release notes"
lead: "A sample changelog. Each release lists what was added, changed and fixed."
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
## 1.0.0

### Added

- A command-line tool to hash, verify, rehash and inspect hashes.
- A compliance mode that refuses algorithms outside its approved list.

### Changed

- The recommended policy now uses Argon2id for new hashes.

## 0.9.0

### Added

- `verify_and_upgrade`, which returns a fresh hash when a stored one is weaker
  than the policy.
- An optional keyed pepper with numbered keys.

### Fixed

- Over-long bcrypt input is now rejected instead of truncated.

## 0.8.0

### Added

- One policy type for Argon2id, bcrypt, scrypt and PBKDF2.
