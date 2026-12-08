---
name: "Your library"
short_name: "Your library"
theme_color: "#ffffff"
title: "Migration guide: move to Your library"
description: "Move from another parser to Your library in one change, with the same functions and clear notes on what differs."
keywords: "parser library, playground, documentation"
author: "Your name"
date: "2026-12-01"
news_publication_date: "2026-12-01"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
eyebrow: "Migration"
headline: "One change. The same call sites."
lead: "Rename the dependency, keep your code, and read the short list of differences."
logo: "/logo.svg"
favicon: ""
touch_icon: ""
social_image: ""
image_origin: ""
org_description: "An open-source parser library with a command line, editor support and an in-browser playground."
repo_url: "https://example.com/your-library"
package_url: "https://example.com/packages/your-library"
api_url: "https://example.com/docs/your-library"
manual_url: "https://example.com/manual/"
foot_link_1_label: "Governance"
foot_link_1_url: "https://example.com/your-library/governance"
owner: "Your name"
owner_url: "https://example.com/"
release: "v1.2.0"
licence: "the MIT licence"
legal_note: "Your library is an independent open-source project."
assurance_data_title: "Your data never leaves your machine."
assurance_data: "The library, the command line and the editor tools run locally, and the playground runs inside your tab."
assurance_input_title: "Built for untrusted input."
assurance_input: "Bounded nesting and size limits by default, with fuzzing on every change."
assurance_licence_title: "Open source, permissively licensed."
assurance_licence: "MIT, with no account, API key or licence server."
---
## The change

Replace the old dependency with Your library. The functions you call keep
their names and their arguments.

## What differs

- Unknown keys are an error in strict mode.
- Limits on depth and size are on by default.
- Errors carry a line and a column.

Questions? See the [FAQ](/faq/).
