---
name: "Pipeline"
author: "Pipeline maintainers"
author_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Released under the MIT licence."
tagline: "Pipeline is a fictional Markdown-to-HTML engine that demonstrates this documentation theme."
license_url: "https://opensource.org/licenses/MIT"
logo: "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%277%27 fill=%27%235a347d%27/%3E%3Cpath d=%27M8 10h16M8 16h11M8 22h6%27 stroke=%27%23fff%27 stroke-width=%273%27 stroke-linecap=%27round%27/%3E%3C/svg%3E"
banner: "https://example.com/images/screenshot.png"
img_origin: ""
form_origin: "https://example.com"
og_locale: "en_GB"
language: "en-GB"
date: "2026-12-08"
schema: "page"
layout: "index"
title: "Pipeline | Docs template for a Markdown publishing engine"
description: "A documentation theme for a Markdown publishing engine: a staged walkthrough, API and CLI reference, sample benchmarks, FAQ filter and contact form."
eyebrow: "Home"
headline: "Pipeline"
lead: "A content pipeline that turns Markdown and templates into minified HTML."
permalink: "https://example.com/"
---

<section class="visage-intro" aria-labelledby="hero-heading">
<div class="wrap">
<p class="lilac-label">Content pipeline · Sample project</p>
<h1 id="hero-heading">Turn Markdown into pages in <em>microseconds.</em><br>No unsafe code. No telemetry.</h1>
<p>Pipeline reads Markdown with front matter, renders it through cached templates and writes validated, minified HTML. Use it as a library inside your own service or as a command-line tool in CI.</p>
<div class="actions">
<a class="primary" href="getting-started/">Get started</a>
<a href="formats/">Supported formats</a>
</div>
<ul class="hero-assurances">
<li>Memory-safe core</li>
<li>Microsecond page builds</li>
<li>Library and command line</li>
</ul>
</div>
</section>

<section class="trust-strip" aria-label="Sample figures for the pipeline">
<div class="wrap">
<ul>
<li><b>~30 µs per page</b><span>Read, parse, render, minify and write, end to end.</span></li>
<li><b>~4 µs to parse</b><span>CommonMark with tables and footnotes, plus YAML front matter.</span></li>
<li><b>~12 µs to render</b><span>Compiled templates held in a shared, thread-safe cache.</span></li>
<li><b>No unsafe code</b><span>Allow-listed HTML and rejected path traversal by default.</span></li>
</ul>
</div>
</section>

<section class="visage-features" id="features" aria-labelledby="features-heading">
<div class="wrap">
<header class="section-heading">
<p class="lilac-label">Architecture</p>
<h2 id="features-heading">Three stages, each replaceable.</h2>
<p>Every stage is a trait, so you can keep the defaults or swap in your own parser, renderer or writer.</p>
</header>
<div class="three-cells">
<article><span>01</span><h3>Process content</h3><p>Extracts front matter, parses Markdown, builds a table of contents and keeps only allow-listed HTML.</p></article>
<article><span>02</span><h3>Render templates</h3><p>Compiles layouts and partials once, then renders each page from a shared cache with strict variables.</p></article>
<article><span>03</span><h3>Generate HTML</h3><p>Checks tag balance, adds escaped metadata, minifies the result and writes it beside your static assets.</p></article>
</div>
</div>
</section>

<section class="visage-process" id="process" aria-labelledby="process-heading">
<div class="wrap">
<p class="lilac-label">How it works</p>
<h2 id="process-heading">From a Markdown file to a minified page.</h2>
<div class="process-grid">
<article><b>1</b><h3>Extract</h3><p>Check the size budget, clean the path and read the front matter.</p><small>Bounded input</small></article>
<article><b>2</b><h3>Parse</h3><p>Turn Markdown, tables and footnotes into clean HTML with a contents list.</p><small>About 4 µs</small></article>
<article><b>3</b><h3>Render</h3><p>Apply the layout, its partials and helpers from the template cache.</p><small>About 12 µs</small></article>
<article><b>4</b><h3>Minify</h3><p>Verify the markup, then collapse whitespace in HTML, CSS and scripts.</p><small>About 8 µs</small></article>
</div>
</div>
</section>

<section class="terminal-stage" aria-labelledby="quickstart-heading">
<div class="wrap terminal-grid">
<div>
<p class="lilac-label">Quick start</p>
<h2 id="quickstart-heading">Install it and build your first site.</h2>
<p>Run the command-line tool to create, build and preview a site, or add the library to your project to embed the pipeline.</p>
<div class="actions">
<a class="primary" href="getting-started/">Read the guide</a>
<a href="api/">API reference</a>
</div>
</div>
<div class="terminal-box">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">terminal</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-comment">&#35; 1. Install the command-line tool</span></div>
<div class="t-line"><span class="t-prompt">$</span>cargo install pipeline-cli</div>
<div class="t-line"><span class="t-prompt">$</span>pipeline new docs</div>
<div class="t-line"><span class="t-comment">&#35; 2. Build and minify</span></div>
<div class="t-line"><span class="t-prompt">$</span>pipeline build --minify</div>
<div class="t-line">{ <span class="t-key">&quot;status&quot;</span>: <span class="t-val">&quot;done&quot;</span>, <span class="t-key">&quot;pages&quot;</span>: <span class="t-val">18</span> }</div>
</div>
</div>
</div>
</section>

<section class="privacy-panel" aria-labelledby="privacy-heading">
<div class="wrap privacy-grid">
<p class="lilac-label">Security</p>
<div>
<h2 id="privacy-heading">Strict input boundaries by default.</h2>
<p>Paths are cleaned before they are read, HTML is checked against an allow-list, inputs have size budgets and the pipeline makes no network calls.</p>
</div>
<a href="security/">Read the security notes <span aria-hidden="true">→</span></a>
</div>
</section>

<section class="visage-faq" id="faq" aria-labelledby="faq-heading">
<div class="wrap faq-layout">
<header>
<p class="lilac-label">Answers</p>
<h2 id="faq-heading">Frequently asked questions</h2>
</header>
<div>
<details>
<summary>Can I use it as a library as well as a command?</summary>
<p>Yes. The same pipeline ships as a library you can call from your own code and as a command-line tool for builds and CI.</p>
</details>
<details>
<summary>Which formats does it read?</summary>
<p>CommonMark with tables, footnotes and strikethrough, YAML front matter and template layouts with partials.</p>
</details>
<details>
<summary>Can I use it commercially?</summary>
<p>Yes. The sample project is under the MIT licence, so you can embed it in open-source and commercial work.</p>
</details>
</div>
</div>
</section>

<section class="visage-closing" aria-labelledby="visage-close">
<div class="wrap">
<div>
<p class="lilac-label">Get started</p>
<h2 id="visage-close">Your content pipeline is infrastructure.<br><em>Make it safe and instant.</em></h2>
</div>
<div>
<p>Install in minutes on Linux, macOS and Windows.</p>
<a class="primary" href="getting-started/">Install Pipeline</a>
</div>
</div>
</section>
