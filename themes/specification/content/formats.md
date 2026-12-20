---
name: "Specification"
short_name: "Specification"
author: "Your Name"
language: "en-GB"
locale: "en_GB"
theme_color: "#22242f"
img_origin: "https://cloudcdn.pro"
form_origin: "https://example.com"
org_type: "Organization"
org_name: "Your Organisation"
org_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Released under the MIT licence."
tagline: "A small, well-tested library that reads document metadata and hands back typed values, with a command-line tool for scripts and CI."
software_name: "yourlib"
software_language: "Rust"
software_runtime: "Rust 1.85 or newer"
software_repo: "https://example.com/yourlib"
software_version: "1.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Formats"
nav_1_url: "/formats/"
nav_2_label: "Reference"
nav_2_url: "/reference/"
nav_3_label: "Security"
nav_3_url: "/security/"
nav_4_label: "FAQ"
nav_4_url: "/faqs/"
nav_cta_label: "Get started"
nav_cta_url: "/getting-started/"
foot_a_title: "Documentation"
foot_a_1_label: "Getting started"
foot_a_1_url: "/getting-started/"
foot_a_2_label: "Supported formats"
foot_a_2_url: "/formats/"
foot_a_3_label: "API and CLI reference"
foot_a_3_url: "/reference/"
foot_a_4_label: "Frequently asked questions"
foot_a_4_url: "/faqs/"
foot_b_title: "Project"
foot_b_1_label: "About"
foot_b_1_url: "/about/"
foot_b_2_label: "Changelog"
foot_b_2_url: "/changelog/"
foot_b_3_label: "Security"
foot_b_3_url: "/security/"
foot_b_4_label: "Contact"
foot_b_4_url: "/contact/"
foot_c_title: "Legal"
foot_c_1_label: "Privacy"
foot_c_1_url: "/privacy/"
foot_c_2_label: "RSS feed"
foot_c_2_url: "/rss.xml"
foot_c_3_label: "Sitemap"
foot_c_3_url: "/sitemap.xml"
translation_key: "formats"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: " aria-current=\"true\""
fr_current: ""
home_rel: ""
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_theme: "Colour theme:"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_breadcrumb: "Breadcrumb"
label_home: "Home"
label_table: "Table"
slug_made_with: "made-with-static-site-generator/"
label_search: "Search"
label_search_placeholder: "Search documentation..."
label_search_close: "close"
label_search_navigate: "navigate"
label_search_open: "open"
label_search_none: "No results found"
label_search_none_for: "No results for “%q”"
label_search_count_one: "%n result found"
label_search_count: "%n results found"
label_key_escape: "Esc"
label_key_enter: "Enter"
label_table_scroll: "Table, scrollable horizontally"
label_made_with: "Made with Static Site Generator"
title: "Supported formats: YAML, TOML and JSON metadata headers"
description: "The three metadata formats Specification reads, how each is detected from its fence, and how to choose one for your documents and pipeline."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
slug: "formats"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Formats"
headline: "Formats Specification reads"
lead: "YAML, TOML and JSON, each detected from its fence."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "WebPage"
---

Specification reads three header formats. Each is detected from its fence, and all three parse into the same value model.

## YAML

A YAML block sits between two `---` lines at the top of the file:

<pre><code>---
title: Hello
tags: [notes, draft]
---
# Body</code></pre>

## TOML

A TOML block sits between two `+++` lines:

<pre><code>+++
title = "Hello"
tags = ["notes", "draft"]
+++
# Body</code></pre>

## JSON

A JSON header is a single object at the very start of the file:

<pre><code>{ "title": "Hello", "tags": ["notes", "draft"] }
# Body</code></pre>

## Choosing a format

- Use **YAML** when people edit the files by hand.
- Use **TOML** when you want explicit types and no indentation rules.
- Use **JSON** when another program writes the files.
