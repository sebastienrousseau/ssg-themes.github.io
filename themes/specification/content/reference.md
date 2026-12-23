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
translation_key: "reference"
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
title: "API and command-line reference for Specification"
description: "The functions Specification exposes, what each returns, and the options of the command-line tool, with short examples for every call."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
slug: "reference"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Reference"
headline: "API and CLI reference"
lead: "Every public function and command-line option."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "WebPage"
---

The library exposes a few small functions, each returning a result rather than panicking on bad input.

<div class="step-item">
<div class="step-header"><span class="step-badge">01</span><h2 class="step-title">Library functions</h2></div>
<div class="table-responsive my-3">
<table class="visage-table">
<thead><tr><th>Function</th><th>Returns</th><th>Description</th></tr></thead>
<tbody>
<tr><td><code>split</code></td><td>header and body</td><td>Finds the fence and returns both halves as slices of the input.</td></tr>
<tr><td><code>detect</code></td><td>format</td><td>Reads the fence and names the header format.</td></tr>
<tr><td><code>parse_with</code></td><td>values</td><td>Parses a header under the limits you pass.</td></tr>
<tr><td><code>to_meta</code></td><td>HTML</td><td>Renders values as escaped <code>&lt;meta&gt;</code> tags.</td></tr>
</tbody>
</table>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">02</span><h2 class="step-title">Command-line tool</h2></div>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">shell: yourlib --help</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-prompt">$</span>yourlib read &lt;file&gt; [--format json|yaml|toml] [--output &lt;path&gt;]</div>
<div class="t-line"><span class="t-prompt">$</span>yourlib check &lt;dir&gt; [--max-depth 8] [--max-keys 64]</div>
</div>
</div>
</div>
