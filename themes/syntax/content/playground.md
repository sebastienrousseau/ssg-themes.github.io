---
name: "Your library"
short_name: "Your library"
theme_color: "#ffffff"
title: "Playground: run the parser in your browser"
description: "Paste a document and see the JSON the parser produces, then turn it back. The engine runs inside your tab; nothing is uploaded."
keywords: "parser library, playground, documentation"
author: "Your name"
date: "2026-12-01"
news_publication_date: "2026-12-01"
layout: "playground"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
eyebrow: "Playground"
headline: "The parser. In your browser."
lead: "The engine runs in this tab. Paste a document and see exactly what the parser sees. Nothing leaves your machine."
nav_playground: "true"
playground_engine: "playground/engine.js"
playground_examples: "playground/examples.json"
playground_engine_name: "the demo engine"
playground_format: "INI"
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
## What you are looking at

The engine on this page is a small demo that reads INI files. Swap in your
own library's WebAssembly build by pointing `playground_engine` in this
page's front matter at it.

"Convert to JSON" calls `parseJson` and shows the result. "Back to INI"
calls `stringify` on it. Comments are not part of the data model, so they
do not come back.

## Things to try

- Load the complex example and convert it.
- Remove an equals sign and watch the error name the line.
