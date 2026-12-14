<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/cmn/v1/logos/cmn.svg" alt="SSG Themes logo" width="128" />
</p>

<h1 align="center">SSG Themes</h1>

<p align="center">
  Official theme repository and starter templates for the Static Site Generator (SSG) ecosystem.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/ssg-themes.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/ssg-themes.github.io/build.yml?branch=main&style=for-the-badge&logo=github" alt="Build" /></a>
  <a href="https://github.com/sebastienrousseau/ssg-themes.github.io/releases"><img src="https://img.shields.io/github/v/release/sebastienrousseau/ssg-themes.github.io?style=for-the-badge&color=fc8d62&logo=git" alt="Release" /></a>
  <a href="https://static-site-generator.com/"><img src="https://img.shields.io/badge/SSG-0.0.77-66c2a5?style=for-the-badge&labelColor=555555&logo=rust" alt="Built with SSG" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/ssg-themes.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/ssg-themes.github.io?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" /></a>
</p>

---

## Contents

**Getting started**

- [Overview](#overview) — architecture and design principles
- [Quick Start](#quick-start) — build and serve locally in minutes

**Ecosystem & Architecture**

- [Features](#features) — core capabilities and performance highlights
- [Technology Stack](#technology-stack) — SSG, Rust, and modern web standards
- [Accessibility checks](#accessibility-checks)

**Operational**

- [Development](#development) — make targets, quality gates, and automated testing
- [Security](#security) — Subresource Integrity (SRI) and Content Security Policy (CSP)
- [License](#license) — dual Apache-2.0 and MIT licensing

---

## Themes

Fifty-nine themes ship in this repository. Every one is held to the same
gates: WCAG AAA colour, a page-weight budget, and no third-party
requests.

| Theme | Category | Description |
| --- | --- | --- |
| [Apex](themes/apex/) | Portfolio | Executive portfolio theme: template inheritance, AAA-gated colour tokens, zero third-party requests. |
| [Atlas](themes/atlas/) | Publication | Editorial and knowledge-hub theme: serif reading column, citation-friendly structure, AAA-gated tokens. |
| [Cadence](themes/cadence/) | Marketing | Performance-cycling theme: cinematic dark stage, rider abstraction and evidence-led specifications. |
| [Cipher](themes/cipher/) | Developer Tools | Security utility theme: Diceware word tables, an entropy readout for every setting and a configuration console, with nothing sent over the network. |
| [Control Centre](themes/control-centre/) | Developer Tools | Operations and security dashboard theme: sidebar app shell, a status ring joined by flows to the systems either side, KPI tiles, severity pills and evidence tables. |
| [Covenant](themes/covenant/) | Marketing | Private-capital theme: black, ivory and red geometry with rigorous portfolio narratives. |
| [Hearth](themes/hearth/) | Marketing | Furniture-catalogue theme: airy product staging, warm materials and practical ownership content. |
| [Intent](themes/intent/) | Portfolio | Editorial design portfolio: expressive serif type, monochrome fields and a studio-ribbon motif. |
| [Kairo](themes/kairo/) | Portfolio | Creative-direction portfolio: cinematic type, energetic orange geometry and substantial case studies. |
| [Kaishi](themes/kaishi/) | Portfolio | Apple-inspired starter theme: translucent sticky header, pill controls and a soft card geometry, on a colour system gated at WCAG AAA. |
| [Kinetic](themes/kinetic/) | Marketing | Work-platform marketing theme: hero, tabbed platform tour, feature grid and island-enhanced pricing, AAA-gated tokens. |
| [Lucid](themes/lucid/) | Documentation | Documentation theme in the U.S. Web Design System documentation-page pattern: side navigation, in-page contents, prev/next pagination, AAA-gated tokens, multilingual. |
| [Noir](themes/noir/) | Marketing | Streetwear-commerce theme: near-black product staging, hard rules and transparent catalogue information. |
| [Prism](themes/prism/) | Marketing | Financial-infrastructure marketing theme: navy masthead with disclosure menus, sloped hero with product mock-ups, product and solution grids, developer code panel and governance metrics, AAA-gated tokens. |
| [Quill](themes/quill/) | Blog | Typographic blog theme: a large tight-tracked wordmark, full-bleed hero, two-column post headers and a monochrome palette. AAA-gated tokens, English and French. |
| [Curio](themes/curio/) | Marketing | AI-shopping theme: bold commerce type, modular product cards and transparent recommendations. |
| [Relay](themes/relay/) | Developer Tools | MCP server and connector theme: a verdict-first readout, severity ledgers and request-level evidence for verification tools. |
| [Passphrase](themes/passphrase/) | Developer Tools | Password-generator app theme: entropy estimators, offline Diceware tables and interactive configuration consoles. |
| [Signal](themes/signal/) | Marketing | Revenue-intelligence theme: luminous dashboard surfaces and grounded, explainable AI copy. |
| [Stablo](themes/stablo/) | Blog | Editorial blog theme: centred wordmark, large featured cards, category labels and author bylines. AAA-gated tokens, English and French. |
| [Steward](themes/steward/) | Marketing | Institutional-finance theme: editorial serif type, a ledger grid and trust-led service narratives. |
| [Velocity](themes/velocity/) | Marketing | Product and starter theme: smallest useful layout set, no build toolchain, AAA-gated tokens. |
| [Visage](themes/visage/) | Marketing | Aesthetic-health theme: clinical whitespace, consent-led copy and a private consultation journey. |
| [Vista](themes/vista/) | Marketing | Spatial-computing product theme: full-bleed dark stage, snap-scrolling feature rail, immersive environment band and silicon spec panel, AAA-gated tokens. |
| [Voxt](themes/voxt/) | Marketing | Developer tools and AI environment showcase theme: high-contrast terminal IDE dock preview, AAA colour tokens, zero third-party requests. |
| [Fleet](themes/fleet/) | Developer Tools | Command-line tool theme for managing many repositories: a product home page and documentation-style content pages behind a sticky top bar, English and French. |
| [Keystone](themes/keystone/) | Developer Tools | JavaScript library product theme: a product home page and documentation-style content pages behind a sticky top bar, English and French. |
| [Spectrum](themes/spectrum/) | Developer Tools | Audio and signal tool theme: a product home page, documentation-style content pages and a contact form behind a sticky top bar, AAA-gated tokens, English and French. |
| [Enclave](themes/enclave/) | Developer Tools | Cryptography library theme: a product home page, documentation-style content pages and a contact form behind a sticky top bar, English and French. |
| [Journal](themes/journal/) | Developer Tools | Logging library theme: a product home page, documentation-style content pages and a contact form behind a sticky top bar, English and French. |
| [Entropy](themes/entropy/) | Developer Tools | Random-number library theme: a product home page, documentation-style content pages and a contact form behind a sticky top bar, English and French. |
| [Vault](themes/vault/) | Developer Tools | Security-service theme on the PRISM design: mega-menu navigation, a product home page, white papers, comparison tables and SDK pages. |
| [Remit](themes/remit/) | Developer Tools | Payments and finance product theme on the PRISM design: mega-menu navigation, a browser demo layout, comparison and evidence pages and a contact form. |
| [Ride](themes/ride/) | Marketing | Sports-club theme for cycling and training: a full-height ride video behind the club crest that loads after the page and stops for reduced motion, card links to training plans and workout routines, and plain policy pages. |
| [Statement](themes/statement/) | Developer Tools | Bank-statement parser theme on the PRISM design: mega-menu navigation, a product home page and long-form content pages. |
| [Launch](themes/launch/) | Developer Tools | Developer-tool launch theme: the Velocity layout set with a terracotta accent, a product home page, documentation-style content pages and a contact form behind a sticky top bar. |
| [Digest](themes/digest/) | Developer Tools | Hashing library theme derived from Cipher: a product home page, documentation-style content pages and a contact form behind a sticky top bar. |
| [Passkey](themes/passkey/) | Marketing | Multilingual password app theme: a language menu, a logo hero home page and documentation-style content pages in English, German, Spanish and French. |
| [Toolkit](themes/toolkit/) | Documentation | Utility library documentation theme in rust orange: a language menu, a hero home page and documentation-style content pages in English, German, Spanish and French. |
| [Metadata](themes/metadata/) | Documentation | Documentation site for a developer library: a sticky top bar, a hero home page with a code terminal, docs-style guide and reference pages, a filterable FAQ, a contact form, an offline page and a 404. Anonymous: every brand string, link and icon comes from front matter. English. |
| [Orbit](themes/orbit/) | Developer Tools | A company home with a family of products: a hero with the company mark, product cards and a family table, a long product page with a scored readout, comparison and FAQ, and documentation pages, on one strict Content-Security-Policy. Anonymous: every name, logo and link comes from front matter. English only. |
| [Specimen](themes/specimen/) | Marketing | Typeface specimen theme: a navy hero, one row per weight and style of the family, a right-to-left page for a second script, a prose page and a 404, on AAA-gated blue light and dark tokens. Every name, link and font stylesheet comes from front matter, and the sample ships no font files. |
| [Studio](themes/studio/) | Marketing | A small studio or agency: a white top bar with a three-state colour mode control, a deep navy hero band with two calls to action, warm paper prose pages, a contact form and a 404, on AAA-gated light, dark and Display P3 tokens. Anonymous: every name, logo, link and host comes from front matter. English only. |
| [Syntax](themes/syntax/) | Developer Tools | A product-site theme for a parser library with an in-browser WebAssembly playground: a banner-led home page, docs-style content pages, release notes, terminal-style shell sessions and a playground page that runs any engine module in the visitor's tab, at AAA colour with a Display P3 accent. |
| [Pipeline](themes/pipeline/) | Documentation | Documentation theme for a content pipeline or developer library: a glass top bar with search and a three-way colour mode, a hero home page with a terminal panel, docs pages with breadcrumbs, an FAQ filter, a contact form and an offline page, on AAA-gated lilac tokens. Brand strings come from front matter. |
| [Scaffold](themes/scaffold/) | Documentation | Documentation site for a CSS framework published in many languages: a glass top bar, centred page headings over one raised content card, a contact form, a thank-you page, an offline page and a 404. Anonymous: every brand string, link and label comes from front matter, so any locale and right-to-left script can use it. English and French. |
| [Almanac](themes/almanac/) | Publication | Daily-content archive theme: one entry a day set large in a serif on an opaque paper card over a full-screen photograph, a dated page for every day, an archive grouped by theme and quiet prose pages, on AAA-gated light, dark and Display P3 tokens. Anonymous: every name, icon, link and photograph comes from front matter. English only. |
| [Document](themes/document/) | Documentation | Document-format library theme with a playground: a language menu, a hero home page with code tabs and a comparison table, docs pages with a sidebar, contents and pager, an in-browser playground page and a 404, in English and French. Every brand string comes from front matter. |
| [Keyless](themes/keyless/) | Developer Tools | A product site for a passwordless security tool: a fixed top bar, a hero with the mark and the brand word, bento feature cards, linked deep-dive cards, an FAQ of disclosure items, a download call to action, a guide page and a 404, with one bright accent on AAA-gated light, dark and Display P3 tokens. Anonymous: every name, mark and link comes from front matter. English only. |
| [Arena](themes/arena/) | Marketing | Sports and fitness training club theme: a top bar with the address and direct lines, a split hero with a photograph beside the copy, a credentials strip, programme cards, a four-phase training plan, coach cards, questions and an enquiry page, on AAA-gated light, dark and Display P3 tokens. Anonymous: every name, link, number and photograph comes from front matter. English only. |
| [Assistant](themes/assistant/) | Documentation | Documentation theme for an AI assistant product in many locales: a top bar with search, version and language menus, a collapsible section sidebar, docs pages with a table of contents, a landing page with an interactive terminal demo, and an offline search and ask dialog. Every brand string and interface label comes from front matter. |
| [Workspace](themes/workspace/) | Developer Tools | In-browser app and validator theme on the PRISM design: a three-column workspace (sources, one input, exports), a tabbed playground, a product home page with a notice band, a notice page with a countdown, a contact form and long-form content pages, at AAA colour in light and dark. Anonymous: the brand, navigation panel, footer, form host and the app's own scripts come from front matter, and the sample ships a small MIT demo app. |
| [Waveform](themes/waveform/) | Developer Tools | A product site for an animation library with live demos: canvas demos beside short copy, an examples gallery whose every live canvas has its own pause button, guide and API pages with code samples and option tables, and a 404, on AAA-gated light, dark and Display P3 tokens. Canvases sit on opaque stages and stop for reduced motion. Anonymous: every name, link, script and image host comes from front matter. English only. |
| [Handbook](themes/handbook/) | Documentation | Single-page setup guide theme: a soft hero with two calls to action and a picture, the whole guide in one reading column with wrapping command blocks, an appendix page and a 404, on AAA-gated blue light and dark tokens. Every name, link, image and software fact comes from front matter. |
| [Profile](themes/profile/) | Publication | Personal profile theme: twelve editorial layouts for writing, research and talks, a 34-locale shell, light and dark tokens, a hash-strict CSP and per-page JSON-LD. |
| [Settlement](themes/settlement/) | Developer Tools | Multilingual product theme for payments and finance tools: a mega menu with a language menu, a terminal hero with proof figures, long-form reference pages and an in-browser app layout, in English and French. Every brand string comes from front matter. |
| [Counsel](themes/counsel/) | Portfolio | Executive advisory and research portfolio theme: translucent sticky top bar, split portrait hero, full-bleed practice and timeline sections, long-form research notes with share and print-QR chrome, and a progressive contact intake form, on AAA-gated light and dark tokens in English and French. Every brand string comes from front matter. |
| [Lapis](themes/lapis/) | Documentation | Library documentation in Luminous Blue (WGSN x Coloro Colour of the Year 2027): the Document theme's layouts and front matter with centred links and a call-to-action pill, a navy home banner with artwork, code tabs in a terminal window, navy page bands, a sidebar, contents, pager and an in-browser playground, on AAA-gated light and dark tokens in English and French. Every brand string comes from front matter. |
| [Manual](themes/manual/) | Documentation | Multi-page technical guide theme: a hero home page with feature cards, guide pages with a grouped section sidebar, breadcrumbs, an in-page contents list and a pager, tip, warning and danger callouts, prose pages and a 404, on AAA-gated green light, dark and Display P3 tokens. Every brand string comes from front matter.

Each links to its own README for installation and layout details.

---
## Overview

`ssg-themes.github.io` is engineered for speed, privacy, and accessibility. Built with **Static Site Generator (SSG)** and the **Skeletonic Design System**, it delivers lightning-fast static page generation, zero third-party tracking cookies, and responsive Apple Human Interface Guidelines (HIG) navigation.

---

## Quick Start

### Prerequisites

Ensure you have `ssg` installed via Cargo:

```bash
cargo install ssg
```

### Local Build & Development

Clone the repository and compile the static assets:

```bash
git clone https://github.com/sebastienrousseau/ssg-themes.github.io.git
cd ssg-themes.github.io

# Build the gallery and all 59 themes into public/
make build

# Serve the built site locally at http://127.0.0.1:8099/
make preview
```

---

## Features

- **Static Site Generator (SSG) Compilation**: High-throughput Markdown and Tera template processing with pre-rendered HTML.
- **Apple HIG Responsive Navigation**: Sticky blur glass header with horizontal/vertical element alignment, squarcle buttons, and mobile hamburger drawer.
- **Subresource Integrity (SRI)**: SHA-384 cryptographic hashing on all external and internal stylesheets and scripts.
- **Content Security Policy (CSP)**: Hardened security headers restricting unvetted origins while permitting high-performance execution.
- **Full Client Search Engine**: Instant multi-term indexing and live modal search via `search-index.json`.
- **System Theme Auto-Detection**: Instant switching between Light, Dark, and System modes with zero visual flash.
- **Accessibility checks** for contrast, keyboard navigation, landmarks, and heading hierarchy.

---

## Technology Stack

| Component | Technology | Description |
|---|---|---|
| **Static Engine** | [Static Site Generator (SSG)](https://static-site-generator.com/) | High-speed Rust static site generator |
| **Design Framework** | [Skeletonic CSS](https://skeletonic.io) | Minimalist, zero-dependency layout engine |
| **Icons & Assets** | [CloudCDN](https://cloudcdn.pro) | Distributed edge CDN for SVG vector assets |
| **Runtime** | Vanilla ECMAScript | Zero runtime framework overhead |

---

## Accessibility checks

The release workflow tests rendered contrast, touch targets, keyboard focus,
reflow, and page semantics. Its SSG scorecards report generator checks.
WCAG 2.2 AAA conformance also requires review of the applicable criteria
across complete pages and processes.

## Development

Build every theme, then run the gates. `make check` is the whole suite and is
what CI runs; the individual targets are there for a faster loop while you
work on one thing.

```bash
make build              # build all themes into public/
make check              # every gate: structure, contrast, weight, audit,
                        # responsive, AAA, links, pa11y, schema
make check-lighthouse   # Mobile + desktop Lighthouse over gallery and themes
make screenshots        # recapture the gallery screenshots from the build
```

Each gate reports what it measured, not just a pass: `make check` prints the
number of pages audited, token pairs compared and renders checked, so a gate
that silently stopped testing anything is visible as a dropped count.

---

## Security

Every deployment adheres to strict security and integrity standards:

- **Zero Inline Code Execution**: All scripts are isolated and digest-verified.
- **Cryptographic Asset Integrity**: Guaranteed Subresource Integrity via SHA-384 digests.
- **Privacy by Default**: No user tracking, analytics cookies, or third-party fingerprinting.

---

## License

Copyright © 2024 - 2026 Sebastien Rousseau. All rights reserved.

Licensed under the Apache License, Version 2.0 or the MIT license at your option.
