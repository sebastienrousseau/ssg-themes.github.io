---
name: "Your library"
short_name: "Your library"
title: "Performance: calibrating the cost of a password hash | Your library"
description: "How long a password hash takes depends on the parameters and the machine: measure it on your own hardware before you choose a policy."
keywords: "password hash cost, calibration, Argon2id parameters, benchmarks"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "How slow should a password hash be?"
lead: "Slow enough to hurt an attacker, fast enough for your sign-in page. Measure it on your own hardware."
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
## Why measure?

A password hash is meant to be slow. The right cost is the highest one your
sign-in path can afford at peak load, and that depends on your servers, not on
someone else's numbers.

## How do I calibrate?

Run the command-line tool's calibration on the machine that will verify
passwords:

```sh
your-library calibrate --target-ms 250
```

It raises the cost until one hash takes about the target time and prints the
parameters to put in your policy.

## What should I record?

| Parameter | Your value |
| :--- | :--- |
| Algorithm | Argon2id |
| Memory | measured |
| Passes | measured |
| Time per hash | measured |

Re-run the calibration when your hardware changes; existing hashes upgrade at
the next sign-in.
