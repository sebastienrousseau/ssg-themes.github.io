---
name: "Digest"
short_name: "Digest"
title: "Security model and vulnerability reports | Digest"
description: "How to report a vulnerability in Digest, what it defends against, what it leaves to you and how to verify a release."
keywords: "security, vulnerability report, threat model"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "Security model and how to check it"
lead: "What the library defends against, what it leaves to you, and how to report a problem."
nav_security: "true"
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
## Reporting a vulnerability

Write to security@example.com with the details. Please do not open a public
issue. You will get an acknowledgement, and a fix is released before the
details are published.

## What it defends against

- Offline guessing after a database leak, by using slow, salted hashes.
- Guessing with the database alone, when a pepper is configured.
- Timing differences in comparisons.

## What it leaves to you

- Rate limiting and account lockout on your sign-in page.
- Keeping the pepper key out of the database and its backups.
- Choosing a cost your hardware can afford.

## Verifying a release

Each release is signed. Check the signature against the published key before
you install it.
