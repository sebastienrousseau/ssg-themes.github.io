---
title: "Lapis quick start | Install and try a query"
description: "Start the Lapis documentation demo with a small input and see the result in the playground."
keywords: "documentation, getting-started"
layout: "doc"
language: "en"
translation_key: "getting-started"
date: "2026-12-08"
schema: "page"
changefreq: "monthly"
eyebrow: "Documentation"
headline: "Get started"
lead: "Install the library, parse a document and query it in a few lines."
prev_href: "/"
prev_label: "Home"
next_href: "/formats/"
next_label: "Formats"
toc_1: "Install"
toc_1_id: "install"
toc_2: "Your first document"
toc_2_id: "first"
toc_3: "Limits"
toc_3_id: "limits"
name: "Your Library"
short_name: "Your Library"
author: "Your Team"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: "/assets/logo.svg"
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "Your Library documentation home page"
org_type: "Organization"
org_name: "Your Team"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Your Library"
software_description: "A small library that reads, edits and writes structured documents, with a query language, a command-line tool and a browser build."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.0.0"
app_name: "Your Library CLI"
app_path: "getting-started/"
app_os: "Linux, macOS, Windows"
lang_1_label: "English"
lang_1_code: "en"
lang_1_url: "/"
lang_1_current: " aria-current=\"true\""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/"
lang_2_current: ""
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Colour theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_docs_nav: "Documentation sections"
label_crumbs: "Breadcrumb"
label_pager: "Page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_copy_md: "Copy Markdown"
label_copy_md_title: "Copy this page as Markdown"
label_copied: "Copied"
label_llms_title: "Documentation index for AI agents"
llms_url: "/llms.txt"
nav_home: "Home"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Playground"
nav_2_url: "/playground/"
nav_3_label: "Formats"
nav_3_url: "/formats/"
nav_4_label: ""
nav_4_url: ""
nav_cta_label: "Source"
nav_cta_url: "https://example.com/source/"
side_1_label: "Get started"
side_1_url: "/getting-started/"
side_2_label: "Formats"
side_2_url: "/formats/"
side_3_label: "Playground"
side_3_url: "/playground/"
foot_1_label: "Get started"
foot_1_url: "/getting-started/"
foot_2_label: "Formats"
foot_2_url: "/formats/"
foot_3_label: "Playground"
foot_3_url: "/playground/"
foot_4_label: "Licence"
foot_4_url: "/licence/"
footer_note: "A small library for structured documents, published under the MIT licence."
side_1_cur: " aria-current=\"page\""
side_2_cur: ""
side_3_cur: ""
---

Use a small input you can read in one glance. This makes it easier to check whether the query selected the intended field. Compare the format reference before using data from a different tool.

<h2 id="install">Install</h2>

Add the library to your project:

```toml
[dependencies]
yourlib = "1.0"
```

Or install the command-line tool:

```bash
cargo install yourlib-cli
```

<h2 id="first">Your first document</h2>

Parse a string, query it and print the result:

```rust
let doc = yourlib::parse("<note><to>Ada</to></note>")?;
for node in doc.query("/note/to")? {
    println!("{}", node.text());
}
```

<h2 id="limits">Limits</h2>

| Limit | Default | What it protects |
| :--- | :--- | :--- |
| Depth | 256 | The stack, against deeply nested input |
| Size | 64 MB | Memory, against oversized files |
| Entities | Off | Memory, against entity expansion |
