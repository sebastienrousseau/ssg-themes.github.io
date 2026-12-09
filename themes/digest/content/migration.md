---
name: "Your library"
short_name: "Your library"
title: "Migration | Your library"
description: "Move password storage to Your library from another hashing library, keeping existing hashes valid and upgrading them at sign-in."
keywords: "migration, move password hashes, bcrypt, Argon2"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Moving password storage to Your library"
lead: "Existing hashes keep working, and move to the current policy as users sign in."
nav_migration: "true"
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
## Before you start

Keep the stored hashes exactly as they are. Nothing needs converting up front.

## Switch the calls

1. Replace your hashing call with `hash(&policy, password)`.
2. Replace your verify call with `verify_and_upgrade(&policy, password, &stored)`.
3. When the outcome carries a new hash, save it.

## What gets upgraded

| Stored format | Verifies | Upgraded at sign-in |
| :--- | :--- | :--- |
| bcrypt (`$2b$`) | Yes | Yes |
| scrypt PHC string | Yes | Yes |
| PBKDF2 PHC string | Yes | Yes |
| Argon2id, weaker parameters | Yes | Yes |

Accounts that never sign in keep their old hash. Decide how long to wait before
you expire them.
