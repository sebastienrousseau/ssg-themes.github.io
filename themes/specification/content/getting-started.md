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
translation_key: "getting-started"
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
title: "Getting started with Specification: install and first steps"
description: "Install Specification, read your first document, set limits for untrusted files and try the command-line tool, step by step with examples."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
slug: "getting-started"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Guide"
headline: "Getting started with Specification"
lead: "Install the library, read a document and set limits in a few minutes."
category: "Documentation"
changefreq: "monthly"
priority: "0.9"
schema_type: "WebPage"
---

Specification reads the metadata block at the top of a document. Follow this guide to add it to a project, try the command-line tool, and set limits for files you do not control.

<div class="install-grid">
<div class="install-card">
<div class="install-card-header"><h2 class="install-card-title">Library</h2><span class="install-card-tag">v1.0</span></div>
<p class="install-card-desc">The splitter, the three parsers and the meta-tag writer.</p>
<pre><code>pkg add yourlib</code></pre>
</div>
<div class="install-card">
<div class="install-card-header"><h2 class="install-card-title">Command-line tool</h2><span class="install-card-tag">Optional</span></div>
<p class="install-card-desc">Read metadata from files in scripts and CI.</p>
<pre><code>pkg install yourlib-cli</code></pre>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">01</span><h2 class="step-title">Read a document</h2></div>
<p>One call splits the header from the body and parses it:</p>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">example: read a document</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-key">let</span> doc = <span class="t-val">&quot;---\ntitle: Hello\n---\n# Body&quot;</span>;</div>
<div class="t-line"><span class="t-key">let</span> (meta, body) = yourlib::split(doc)?;</div>
<div class="t-line">assert_eq!(meta.get(<span class="t-val">&quot;title&quot;</span>), Some(<span class="t-val">&quot;Hello&quot;</span>));</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">02</span><h2 class="step-title">Set limits for untrusted files</h2></div>
<p>Cap nesting depth and key count before parsing a file someone else wrote:</p>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">example: parse with limits</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-key">let</span> options = Options { max_depth: <span class="t-val">8</span>, max_keys: <span class="t-val">64</span> };</div>
<div class="t-line"><span class="t-key">let</span> meta = yourlib::parse_with(header, options)?;</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">03</span><h2 class="step-title">Use the command-line tool</h2></div>
<p>Print a file's metadata as JSON, or write it to another format:</p>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">shell: yourlib</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-prompt">$</span>yourlib read post.md --format json</div>
<div class="t-line"><span class="t-prompt">$</span>yourlib read post.md --format yaml --output meta.yaml</div>
</div>
</div>
</div>

<div class="doc-visual-card">
<picture>
<source media="(max-width: 40rem)" srcset="https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-320.webp 320w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-640.webp 640w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1200.webp 1200w" sizes="100vw">
<img src="https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1200.webp" srcset="https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-640.webp 640w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1200.webp 1200w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1920.webp 1920w" sizes="(max-width: 40rem) 100vw, 80rem" width="1200" height="675" alt="A hand writing with a brush and black ink on white paper" loading="lazy" decoding="async">
</picture>
<div class="doc-visual-caption">Every parse runs in local memory, with no network access and no global state.</div>
</div>
