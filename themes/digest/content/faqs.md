---
name: "Digest"
short_name: "Digest"
title: "Password hashing questions about Digest | Digest"
description: "Answers about Digest: choosing an algorithm, migrating hashes, peppers, long passwords and the licence."
keywords: "FAQ, password hashing questions, Argon2id, bcrypt, pepper"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions about hashing passwords with Digest"
lead: "Short answers first; each links to the page with the detail where there is one."
nav_faqs: "true"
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
## Which algorithm should I use?

Argon2id for new systems. Keep bcrypt, scrypt or PBKDF2 only to verify hashes
you already store; they upgrade at sign-in. See [features](/features/).

## Can I move from another library?

Yes. Stored PHC strings and bcrypt hashes verify as they are, and each one is
replaced at the next successful sign-in. See [migration](/migration/).

## What is a pepper?

A secret key mixed into every hash and kept outside the database, so a copied
database alone is not enough to test guesses offline.

## What happens to very long passwords?

bcrypt reads only the first 72 bytes, so the library rejects longer input under
a bcrypt policy instead of truncating it silently.

## What is the licence?

MIT. See [terms](/terms/).
