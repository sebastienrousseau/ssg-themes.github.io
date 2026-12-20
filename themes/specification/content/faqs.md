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
translation_key: "faqs"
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
title: "Frequently asked questions about Specification"
description: "Answers to common questions about Specification: formats, encodings, limits for untrusted files, escaping, installation and licence."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "faqs"
slug: "faqs"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Questions"
headline: "Questions about Specification"
lead: "Short answers on formats, security and everyday use."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "FAQPage"
---

<section class="faq" aria-labelledby="faq-formats">
<h2 id="faq-formats" class="faq-title">Formats</h2>
<div class="faq-list">
<details class="faq-item"><summary>Which formats can it read?</summary><div class="faq-answer"><p>YAML between <code>---</code> fences, TOML between <code>+++</code> fences, and a leading JSON object.</p></div></details>
<details class="faq-item"><summary>Does it handle byte-order marks and Windows line endings?</summary><div class="faq-answer"><p>Yes. A leading byte-order mark is skipped, and both <code>\n</code> and <code>\r\n</code> line endings are accepted.</p></div></details>
<details class="faq-item"><summary>Does it copy the document body?</summary><div class="faq-answer"><p>No. The body is returned as a slice of your input.</p></div></details>
</div>
</section>

<section class="faq" aria-labelledby="faq-security">
<h2 id="faq-security" class="faq-title">Security</h2>
<div class="faq-list">
<details class="faq-item"><summary>How do I limit untrusted files?</summary><div class="faq-answer"><p>Pass options with a maximum depth and key count; a file over either limit returns an error.</p></div></details>
<details class="faq-item"><summary>Are meta tags escaped?</summary><div class="faq-answer"><p>Yes. Every value is HTML-escaped before it is written into a tag.</p></div></details>
</div>
</section>

<section class="faq" aria-labelledby="faq-usage">
<h2 id="faq-usage" class="faq-title">Usage</h2>
<div class="faq-list">
<details class="faq-item"><summary>How do I add it to a project?</summary><div class="faq-answer"><p>Add the package with your package manager, then call <code>split</code> on a document.</p></div></details>
<details class="faq-item"><summary>Is the command-line tool required?</summary><div class="faq-answer"><p>No. The default build is the library alone.</p></div></details>
<details class="faq-item"><summary>Under what licence is it released?</summary><div class="faq-answer"><p>The MIT licence.</p></div></details>
</div>
</section>
