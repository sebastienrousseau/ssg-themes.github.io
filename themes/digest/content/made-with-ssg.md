---
name: "Digest"
short_name: "Digest"
title: "Colophon: how the Digest site is built | Digest"
description: "How the Digest site is built: Markdown pages, SSG and the Digest theme, and the checks continuous integration runs before deploying."
keywords: "digest colophon, static site"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "How the Digest site is built"
lead: "A static site with no server code, which suits a library about keeping secrets."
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

## How is this site built?

Each page is Markdown, built by
[SSG](https://static-site-generator.com/), an open-source static site
generator, with the Digest theme. Continuous integration builds and
deploys every change; no built output is committed.

## Why static?

There is no server code, database or login on this site, so there is no
password store here to protect. The only place you send anything is the
[contact form](/contact/).

## What does the build check?

The theme's colour contrast first, then the generator's quality gate and
audit: structured data, links, metadata, accessibility, the content
security policy and Subresource Integrity hashes. A failure stops the
deployment.
