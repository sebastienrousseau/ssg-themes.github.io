---
name: "Your library"
short_name: "Your library"
theme_color: "#ffffff"
title: "Developer docs: install and use Your library"
description: "Install the library and the command line, parse your first document and turn on strict mode."
keywords: "parser library, playground, documentation"
author: "Your name"
date: "2026-12-01"
news_publication_date: "2026-12-01"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
eyebrow: "Developer docs"
headline: "Ten lines to your first parse."
lead: "Install the package, read a document and handle the error."
nav_docs: "true"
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
## Install

```sh
add your-library
```

## Parse a document

```rust
let doc = your_library::parse(text)?;
println!("{}", doc["name"]);
```

## Strict mode

Strict mode turns an unknown key into an error that names the field you
probably meant. Turn it on for anything read at start-up.

## The command line

```sh
your-library-cli check settings.conf
```

It exits non-zero on the first problem and prints the line and column.
