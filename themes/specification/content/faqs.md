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
title: "Frequently asked questions about Specification"
description: "Answers to common questions about Specification: formats, encodings, limits for untrusted files, escaping, installation and licence."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "faqs"
slug: "faqs"
banner: "https://cloudcdn.pro/stocks/images/corporate-finance-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Questions"
headline: "Questions about Specification"
lead: "Filter the questions by topic or keyword."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "FAQPage"
---

<div class="faq-container">
<div class="faq-search-box">
<span class="faq-search-icon" aria-hidden="true"></span>
<input type="search" class="faq-search-input" id="faqSearchInput" placeholder="Filter questions by keyword" aria-label="Filter the questions" />
</div>

<div class="faq-filter-pills" role="group" aria-label="Question categories">
<button class="faq-pill active" data-filter="all" type="button" aria-pressed="true">All questions <span class="pill-count">8</span></button>
<button class="faq-pill" data-filter="formats" type="button" aria-pressed="false">Formats <span class="pill-count">3</span></button>
<button class="faq-pill" data-filter="security" type="button" aria-pressed="false">Security <span class="pill-count">2</span></button>
<button class="faq-pill" data-filter="usage" type="button" aria-pressed="false">Usage <span class="pill-count">3</span></button>
</div>

<div class="faq-action-bar">
<span class="faq-count-label" id="faqCountLabel" aria-live="polite">Showing 8 of 8 questions</span>
<button type="button" class="faq-toggle-all-btn" id="faqToggleAllBtn" aria-expanded="false">
<span class="btn-text">Expand all</span>
<span class="chevron" aria-hidden="true"></span>
</button>
</div>

<div class="faq-list" id="faqList">
<details class="faq-card" data-category="formats">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Formats</span>
<span class="faq-question">Which formats can it read?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>YAML between <code>---</code> fences, TOML between <code>+++</code> fences, and a leading JSON object.</p>
</div>
</details>
<details class="faq-card" data-category="formats">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Encoding</span>
<span class="faq-question">Does it handle byte-order marks and Windows line endings?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>Yes. A leading byte-order mark is skipped, and both <code>\n</code> and <code>\r\n</code> line endings are accepted.</p>
</div>
</details>
<details class="faq-card" data-category="formats">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Body</span>
<span class="faq-question">Does it copy the document body?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>No. The body is returned as a slice of your input.</p>
</div>
</details>
<details class="faq-card" data-category="security">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Limits</span>
<span class="faq-question">How do I limit untrusted files?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>Pass options with a maximum depth and key count; a file over either limit returns an error.</p>
</div>
</details>
<details class="faq-card" data-category="security">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Escaping</span>
<span class="faq-question">Are meta tags escaped?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>Yes. Every value is HTML-escaped before it is written into a tag.</p>
</div>
</details>
<details class="faq-card" data-category="usage">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Library</span>
<span class="faq-question">How do I add it to a project?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>Add the package with your package manager, then call <code>split</code> on a document.</p>
</div>
</details>
<details class="faq-card" data-category="usage">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Tool</span>
<span class="faq-question">Is the command-line tool required?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>No. The default build is the library alone.</p>
</div>
</details>
<details class="faq-card" data-category="usage">
<summary class="faq-summary">
<span class="faq-question-wrap">
<span class="faq-category-badge">Licence</span>
<span class="faq-question">Under what licence is it released?</span>
</span>
<span class="faq-icon" aria-hidden="true"></span>
</summary>
<div class="faq-answer">
<p>The MIT licence.</p>
</div>
</details>
</div>

<div class="faq-no-results" id="faqNoResults">
<p>No questions match that filter.</p>
<button type="button" class="faq-reset-btn" id="faqResetBtn">Show all questions</button>
</div>
</div>
