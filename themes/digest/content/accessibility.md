---
name: "Digest"
short_name: "Digest"
title: "Accessibility of the Digest documentation | Digest"
description: "How the Digest docs keep code samples, hash strings, tables and the mode control usable with assistive technology, and how to report a barrier."
keywords: "digest accessibility, accessibility statement"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibility"
headline: "Reading the Digest docs with assistive technology"
lead: "The guides, code samples and tables on this site should work with a keyboard, a screen reader or zoom."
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

## What does the site do?

- Code samples, including long PHC hash strings such as
  `$argon2id$v=19$...`, are text in code blocks, so they can be read aloud,
  zoomed and copied instead of retyped.
- The API, algorithm and calibration tables have header rows, so each cell
  is announced with its column.
- Every text colour pair is checked at a contrast ratio of at least 7:1, and
  borders and focus rings at 3:1, in light and dark mode; the build fails if
  one falls short.
- The light and dark control states its current mode in text for screen
  readers. On small screens the menu is a disclosure button that announces
  whether it is open, and Escape closes it.
- Every page has a skip link, one level-one heading and a language
  attribute.

## How is it checked?

Each build runs the theme's contrast check and the site generator's audit,
which includes its WCAG checks. A failure stops the deployment.

## How do I report a barrier?

Use the [contact form](/contact/). Tell us the page and, if a code sample
was the problem, which one; security reports still go through the
[security page](/security/).
