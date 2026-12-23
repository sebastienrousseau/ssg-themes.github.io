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
translation_key: "index"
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
title: "Specification: a theme for library specification docs"
description: "Explain structured front matter and typed values, with integration examples for developers building content pipelines."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "index"
slug: "index"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Document metadata library"
headline: "Metadata in, typed values out."
lead: "Read YAML, TOML and JSON headers in one pass, with limits for untrusted files."
category: "Documentation"
changefreq: "monthly"
priority: "1.0"
schema_type: "SoftwareSourceCode"
---

<section class="visage-intro" aria-labelledby="hero-heading">
<div class="wrap">
<p class="lilac-label">Document metadata library · v1.0 · Open source</p>
<h1 id="hero-heading">Metadata in, <em>typed values out.</em></h1>
<p>Specification reads the YAML, TOML or JSON block at the top of a document. It checks that block against the limits you set, then hands back typed values and the untouched body. It ships as a library and a small command-line tool.</p>
<div class="actions">
<a class="primary" href="/getting-started/">Install the library</a>
<a href="/formats/">See the formats</a>
</div>
<ul class="hero-assurances">
<li>YAML, TOML and JSON</li>
<li>No copies of the body</li>
<li>Limits for untrusted input</li>
</ul>
</div>
</section>

<section class="trust-strip" aria-label="What the library guarantees">
<div class="wrap">
<ul>
<li><b>3 formats</b><span>YAML (<code>---</code>), TOML (<code>+++</code>) and JSON (<code>{ }</code>), detected from the fence.</span></li>
<li><b>Zero-copy body</b><span>You get the document body as a slice of your input, never a copy.</span></li>
<li><b>Full test coverage</b><span>Unit, property and fuzz tests run on every change.</span></li>
<li><b>Input limits</b><span>Cap nesting depth and key count before a hostile file costs you memory.</span></li>
</ul>
</div>
</section>

<section class="analysis-stage" aria-labelledby="pipelines-heading">
<div class="wrap image-shell">
<picture>
<source media="(max-width: 40rem)" srcset="https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-320.webp 320w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-640.webp 640w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp 1200w" sizes="100vw">
<img src="https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp" srcset="https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-640.webp 640w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp 1200w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1920.webp 1920w" sizes="(max-width: 40rem) 100vw, 80rem" width="1200" height="675" alt="An open reference book of printed tables on a wooden desk" loading="lazy" decoding="async">
</picture>
<div class="consultation-card">
<p class="lilac-label">Content pipelines</p>
<h2 id="pipelines-heading">One parser for every content source</h2>
<p>Replace hand-written regular expressions with a single, tested library. Read Markdown with any of the three header formats and get the same typed map back.</p>
<a class="primary" href="/reference/">Read the reference <span aria-hidden="true">↗</span></a>
</div>
</div>
</section>

<section class="visage-features" aria-labelledby="features-heading">
<div class="wrap">
<header class="section-heading">
<p class="lilac-label">How it works</p>
<h2 id="features-heading">Predictable on trusted files, careful with untrusted ones.</h2>
<p>Each step is a separate function, so you pay only for the work you ask for.</p>
</header>
<div class="three-cells">
<article><span>01</span><h3>Split</h3><p>Find the metadata fence in a single forward scan and return the header and body as borrowed slices.</p></article>
<article><span>02</span><h3>Parse</h3><p>Read the header as YAML, TOML or JSON into one value model, with the same accessors for all three.</p></article>
<article><span>03</span><h3>Emit</h3><p>Write the values back in any format, or render them as escaped HTML <code>&lt;meta&gt;</code> tags.</p></article>
</div>
</div>
</section>

<section class="visage-process" aria-labelledby="process-heading">
<div class="wrap">
<p class="lilac-label">The pipeline</p>
<h2 id="process-heading">One pass from raw document to checked output.</h2>
<div class="process-grid">
<article><b>1</b><h3>Slice</h3><p>Strip a byte-order mark and split the header from the body without copying either.</p><small>split(&amp;input)</small></article>
<article><b>2</b><h3>Detect</h3><p>Read the fence to decide whether the header is YAML, TOML or JSON.</p><small>detect(&amp;header)</small></article>
<article><b>3</b><h3>Check</h3><p>Parse with your limits on depth, key count and required fields.</p><small>parse(&amp;header, options)</small></article>
<article><b>4</b><h3>Emit</h3><p>Serialise the values, or render meta tags for a page head.</p><small>to_meta(&amp;values)</small></article>
</div>
</div>
</section>

<section class="terminal-stage" aria-labelledby="quickstart-heading">
<div class="wrap terminal-grid">
<div>
<p class="lilac-label">Quick start</p>
<h2 id="quickstart-heading">Add the library or install the tool</h2>
<p>Call the library from your own code, or use the command-line tool to read metadata in scripts and CI.</p>
<div class="actions">
<a class="primary" href="/getting-started/">Full guide →</a>
<a href="/reference/">API and CLI reference</a>
</div>
</div>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">shell: yourlib 1.0</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-comment"># 1. Add the library, or install the tool</span></div>
<div class="t-line"><span class="t-prompt">$</span>pkg add yourlib</div>
<div class="t-line"><span class="t-prompt">$</span>pkg install yourlib-cli</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment"># 2. Read a document's metadata</span></div>
<div class="t-line"><span class="t-key">let</span> (meta, body) = yourlib::split(doc)?;</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment"># 3. Print it as JSON</span></div>
<div class="t-line"><span class="t-prompt">$</span>yourlib read post.md --format json</div>
</div>
</div>
</div>
</section>

<section class="privacy-panel" aria-labelledby="security-heading">
<div class="wrap privacy-grid">
<p class="lilac-label">Built for untrusted input</p>
<div>
<h2 id="security-heading">Bounded work on every file.</h2>
<p>Limits on depth and key count stop a crafted file before it allocates, and every parser runs under continuous fuzzing.</p>
</div>
<a href="/security/">Read the security notes <span aria-hidden="true">↓</span></a>
</div>
</section>

<section class="faq visage-faq" aria-labelledby="faq-heading">
<div class="wrap">
<p class="lilac-label">Clear answers</p>
<h2 id="faq-heading" class="faq-title">Frequently asked questions</h2>
<div class="faq-list">
<details class="faq-item"><summary>Which formats can it read?</summary><div class="faq-answer"><p>YAML between <code>---</code> fences, TOML between <code>+++</code> fences, and a leading JSON object. All three parse into the same value model.</p></div></details>
<details class="faq-item"><summary>Does it copy the document body?</summary><div class="faq-answer"><p>No. You get the body as a slice of your input. Specification only turns the header into owned values.</p></div></details>
<details class="faq-item"><summary>How do I limit untrusted files?</summary><div class="faq-answer"><p>Pass options with a maximum depth and key count. A file over either limit returns an error before the parser reads it all.</p></div></details>
<details class="faq-item"><summary>Is the command-line tool required?</summary><div class="faq-answer"><p>No. The default build is the library alone; the tool is an optional extra.</p></div></details>
</div>
</div>
</section>

<section class="visage-closing" aria-labelledby="closing-heading">
<div class="wrap">
<div>
<p class="lilac-label">Get started</p>
<h2 id="closing-heading">Metadata is the first thing you read.<br><em>Read it the same way every time.</em></h2>
</div>
<div>
<p>Install the library in a minute on Linux, macOS or Windows.</p>
<a class="primary" href="/getting-started/">Install Specification</a>
</div>
</div>
</section>
