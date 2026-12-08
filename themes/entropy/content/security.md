---
name: "Your library"
short_name: "Your library"
title: "Security | Your library"
description: "How to report a vulnerability in Your library, which generator to use for secrets and what the library does not promise."
keywords: "security, cryptographically secure random, vulnerability report"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "Security"
lead: "Which generator to use for secrets, what is promised and how to report a problem."
nav_security: "true"
brand_name: "Your library"
brand_id: "your-library"
product_description: "A sample random-number library: a fast default generator, optional alternative and cryptographically secure backends, distributions and quasi-random sequences."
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
licence_note: "Your library is free software under the MIT licence."
form_origin: "https://example.com"
nav_feature_1_anchor: "a-fast-default-generator"
nav_feature_1_title: "A fast default"
nav_feature_1_desc: "Small state, seeded from the operating system."
nav_feature_2_anchor: "choosing-a-backend"
nav_feature_2_title: "Several backends"
nav_feature_2_desc: "Fast, small or cryptographically secure."
nav_feature_3_anchor: "reproducible-sequences"
nav_feature_3_title: "Reproducible sequences"
nav_feature_3_desc: "Seeds, snapshots and split streams."
nav_feature_4_anchor: "no-std-and-webassembly"
nav_feature_4_title: "no_std and WebAssembly"
nav_feature_4_desc: "Embedded and wasm32 builds checked in CI."
nav_start_desc: "Add the library and draw a first number."
nav_guide_desc: "Methods, backends and build features."
nav_migration_desc: "Move over from another random-number library."
nav_performance_desc: "How to time each backend on your hardware."
footer_feature_1_anchor: "a-fast-default-generator"
footer_feature_1_label: "Default generator"
footer_feature_2_anchor: "choosing-a-backend"
footer_feature_2_label: "Backends"
footer_feature_3_anchor: "distributions"
footer_feature_3_label: "Distributions"
footer_feature_4_anchor: "reproducible-sequences"
footer_feature_4_label: "Reproducible sequences"
footer_feature_5_anchor: "quasi-random-sequences"
footer_feature_5_label: "Quasi-random sequences"
footer_feature_6_anchor: "no-std-and-webassembly"
footer_feature_6_label: "no_std and WebAssembly"
---
## How do I report a vulnerability?

Write to security@example.com. Do not open a public issue. You will get an
acknowledgement, and a fix is released before the problem is made public.

## Which generator can I use for secrets?

Only `Random::new_secure()`, from the `crypto` feature. The other backends
are fast and statistically good, but predictable from their output.

## What does it not promise?

Constant-time operation. Do not use the library where timing could leak a
secret.

## How do I verify a release?

Every release is signed, and ships with a bill of materials. Check the
signature before you deploy it.
