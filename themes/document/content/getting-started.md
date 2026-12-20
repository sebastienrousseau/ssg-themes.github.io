---
title: "Install Document and make a first edit | Document"
description: "Add the Document library or its command-line tool, parse a sample file, rename an element and write it back, then review the default input limits."
keywords: "document library install, first edit, input limits"
layout: "doc"
language: "en"
translation_key: "getting-started"
date: "2026-12-08"
schema: "page"
changefreq: "monthly"
eyebrow: "Documentation"
headline: "Get started with Document"
lead: "Install the library, parse a file, change one element and write it back."
prev_href: "/"
prev_label: "Home"
next_href: "/formats/"
next_label: "Formats"
toc_1: "Install"
toc_1_id: "install"
toc_2: "Your first edit"
toc_2_id: "first"
toc_3: "Limits"
toc_3_id: "limits"
name: "Document"
short_name: "Document"
author: "Document maintainers"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: ""
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "Document theme home page with code tabs and a comparison table"
org_type: "Organization"
org_name: "Document maintainers"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Document"
software_description: "A fictional sample library that parses, edits and writes markup documents while keeping their formatting, with a query language, a command-line tool and a browser build."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.0.0"
app_name: "Document CLI"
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
footer_note: "Document is a fictional editing library that demonstrates this theme. The sample content is published under the MIT licence."
side_1_cur: " aria-current=\"page\""
side_2_cur: ""
side_3_cur: ""
---

<h2 id="install">Install</h2>

Add Document to a Rust project:

```toml
[dependencies]
document = "1.0"
```

Or install the command-line tool to edit files from a terminal:

```bash
cargo install document-cli
```

<h2 id="first">Your first edit</h2>

Parse a string, rename one element and write the result. Everything you did not touch, from attribute order to quoting, comes back as it went in:

```rust
let mut doc = document::parse("<note><to>Ada</to></note>")?;
doc.rename("/note/to", "recipient")?;
println!("{}", doc.write());
```

<h2 id="limits">Limits</h2>

The defaults are safe for untrusted input. Raise a limit only for files you produce yourself.

| Limit | Default | What it protects |
| :--- | :--- | :--- |
| Depth | 256 | The stack, against deeply nested input |
| Size | 64 MB | Memory, against oversized files |
| Entities | Off | Memory, against entity expansion |
