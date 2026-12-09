---
name: "Your library"
short_name: "Your library"
theme_color: "#ffffff"
title: "Your library: a fast, strict parser for your format"
description: "A parser library for your format, with a command line, editor support and an in-browser playground. Every test case, clear errors and one version."
keywords: "parser library, playground, documentation"
author: "Your name"
date: "2026-12-01"
news_publication_date: "2026-12-01"
layout: "index"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
eyebrow: "Your library"
headline: "Fast, strict parsing. In every place you work."
lead: "The parser under your services, your pipelines and your editor. Every official test case. Clear errors. One version across four tools."
nav_home: "true"
install: "add your-library"
trust_1: "Every official test case"
trust_2: "Clear errors with line and column"
trust_3: "Four tools. One version."
trust_4: "MIT licensed"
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
<!-- Three statements, one idea each. -->
<section class="section section-soft" aria-labelledby="pillars-heading">
  <div class="container stack">
    <h2 id="pillars-heading" class="statement">Every case. No surprises. One version.</h2>
    <div class="pillars">
      <div class="pillar">
        <p class="pillar-num">100<span>%</span></p>
        <h3>Every test case in the specification.</h3>
        <p>The full conformance suite runs on every change. The same document gives the same answer in your code, in the shell, in your editor and in the browser.</p>
      </div>
      <div class="pillar">
        <p class="pillar-num">0</p>
        <h3>Crashes on hostile input.</h3>
        <p>Limits on depth, size and repetition are on by default. A malicious file is an error with a line and a column, never a crash.</p>
      </div>
      <div class="pillar">
        <p class="pillar-num">4<span>×1</span></p>
        <h3>Four tools. One version number.</h3>
        <p>The library, the command line, the editor support and the browser build release together, so which version you have has one answer.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="lineup-heading">
  <div class="container stack">
    <div class="stack section-intro">
      <p class="eyebrow">The family</p>
      <h2 id="lineup-heading">One parser. Four ways to reach it.</h2>
      <p class="lead">Every tool below is the same engine, wrapped for the place you meet your files.</p>
    </div>
    <div class="lineup">
      <a class="lineup-item" href="/docs/">
        <p class="lineup-name">your-library</p>
        <p class="lineup-tag">The library. Typed, lossless, fast.</p>
      </a>
      <a class="lineup-item" href="/docs/">
        <p class="lineup-name">your-library-cli</p>
        <p class="lineup-tag">Format. Validate. Fail the build, not the deploy.</p>
      </a>
      <a class="lineup-item" href="/ecosystem/">
        <p class="lineup-name">your-library-lsp</p>
        <p class="lineup-tag">Diagnostics as you type, in any editor.</p>
      </a>
      <a class="lineup-item" href="/playground/">
        <p class="lineup-name">your-library-wasm</p>
        <p class="lineup-tag">The same parser, in the browser tab.</p>
      </a>
    </div>
    <p class="section-link"><a href="/ecosystem/">Explore the whole family</a></p>
  </div>
</section>

<section class="section section-soft" aria-labelledby="chapters-heading">
  <div class="container stack">
    <h2 id="chapters-heading" class="visually-hidden">What it does</h2>
    <div class="chapter">
      <div class="chapter-text">
        <p class="eyebrow">Lossless editing</p>
        <h3>Change one value. Keep every byte you did not touch.</h3>
        <p>The lossless tree reproduces your file exactly: comments, blank lines, quoting and indentation. A tool that bumps a version rewrites one span and nothing else.</p>
        <p><a href="/docs/">See the editing API</a></p>
      </div>
      <div class="chapter-code">
<pre tabindex="0" role="region" aria-label="Lossless edit example, scrollable"><code>let mut doc = parse_document(text)?;
doc.set("version", "1.2.0")?;
// Everything else: untouched.</code></pre>
      </div>
    </div>
    <div class="chapter chapter-reverse">
      <div class="chapter-text">
        <p class="eyebrow">Clear errors</p>
        <h3>Refuses the wrong thing. Says where.</h3>
        <p>Every error names the file, the line and the column, and says what was expected. The limits are on by default and yours to tune.</p>
        <p><a href="/security/">Read the security page</a></p>
      </div>
      <div class="chapter-code">
<pre tabindex="0" role="region" aria-label="Error example, scrollable"><code>error: nesting limit exceeded
  --> settings.conf:12:5
   = limit: 128 levels</code></pre>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="usecases-heading">
  <div class="container stack">
    <div class="stack section-intro">
      <p class="eyebrow">Where it runs</p>
      <h2 id="usecases-heading">Built for the configuration that runs the business.</h2>
    </div>
    <div class="usecases">
      <a class="usecase" href="/solutions/">
        <h3>Services</h3>
        <p>Settings read strictly at start-up, and edited without touching a neighbouring line.</p>
      </a>
      <a class="usecase" href="/solutions/">
        <h3>Platforms</h3>
        <p>Many documents, parsed in parallel and validated on every commit.</p>
      </a>
      <a class="usecase" href="/solutions/">
        <h3>Build pipelines</h3>
        <p>Pipeline definitions checked before they run, with a non-zero exit the moment something is wrong.</p>
      </a>
      <a class="usecase" href="/playground/">
        <h3>The browser</h3>
        <p>The same parser in a web page, for previews and validation with nothing uploaded.</p>
      </a>
    </div>
  </div>
</section>

<section class="section section-soft" aria-labelledby="ready-heading">
  <div class="container stack">
    <div class="stack section-intro">
      <p class="eyebrow">Ready for review</p>
      <h2 id="ready-heading">The evidence your reviewers will ask for, in every release.</h2>
    </div>
    <div class="bento">
      <div class="card">
        <h3>A bill of materials</h3>
        <p>Every release ships a software bill of materials listing what it is built from.</p>
      </div>
      <div class="card">
        <h3>Signed releases</h3>
        <p>Every artefact is signed, and every release says how to check it.</p>
      </div>
      <div class="card">
        <h3>Measured conformance</h3>
        <p>The conformance figures come from a command anyone can run.</p>
      </div>
      <div class="card">
        <h3>Vetted dependencies</h3>
        <p>A short dependency list, each one reviewed and checked on every change.</p>
      </div>
    </div>
    <p class="section-link"><a href="/compliance/">See what every release ships</a></p>
  </div>
</section>

<section class="section" aria-labelledby="body-heading">
  <div class="container prose">
    <h2 id="body-heading" class="visually-hidden">About Your library</h2>

## Why it exists

Configuration is code that nobody tests. It is read at start-up, trusted and
acted on. When the parser gets it wrong, the failure looks like a business
decision. So the parser has to be right, every time, everywhere.

Your library starts from the specification, runs every official test case on
every change and caps every limit a hostile document could exploit. Then it
takes that one parser everywhere people meet the format: a service, a build
pipeline, an editor and a browser tab.

  </div>
</section>

<section class="section" aria-labelledby="cta-heading">
  <div class="container">
    <div class="cta-band">
      <div class="stack">
        <h2 id="cta-heading">Start with one line.</h2>
        <p>Add the package and parse your first document in a few lines of code.</p>
      </div>
      <div class="cta-row">
        <a class="btn btn-primary" href="/docs/">Get started</a>
        <a class="btn btn-outline" href="https://example.com/your-library" rel="noopener noreferrer">Source code</a>
      </div>
    </div>
  </div>
</section>
