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

Thirty themes ship in this repository, all set in the Skeletonic system
type stack (SF Pro on Apple devices, the platform's own UI face elsewhere,
nothing downloaded). Every one is held to the same gates: WCAG AAA colour,
a page-weight budget, and no third-party requests. The descriptions below,
the gallery cards and `llms.txt` are generated from each theme's
`theme.json` (`python3 scripts/gallery_cards.py sync`).

| Theme | Category | Description |
| --- | --- | --- |
| [Research](themes/research/) | Publication | Essay and research theme in a blue-hour palette: a calm reading column, citation cards, dated corrections, tag pages and room for long-form research notes. |
| [Product](themes/product/) | Marketing | Product launch theme for things you can hold: highlights that walk through the product, a bento of specs as benefits, finishes, a model comparison, tech specs and a pre-order form. |
| [Dashboard](themes/dashboard/) | Developer Tools | Admin dashboard theme: a sidebar app shell, KPI tiles, SVG charts, sortable tables, a detail drawer and a settings page. |
| [Investment](themes/investment/) | Marketing | Private equity firm theme: an investment criteria sheet, a sample portfolio grid, team, insights and responsible investment, with every figure labelled. |
| [Ecommerce](themes/ecommerce/) | Marketing | Storefront theme for furniture and homeware: collection filters, product pages with dimensions and care, a demo basket and clear delivery terms. |
| [Portfolio](themes/portfolio/) | Portfolio | Creative direction portfolio theme: an ivory and antique-gold palette, golden-ratio proportions and photo-led case studies and commissions. |
| [SaaS](themes/saas/) | Marketing | SaaS marketing theme: a hero, a tabbed platform tour, a feature grid and a pricing table with a monthly and annual toggle. |
| [Docs](themes/docs/) | Documentation | Documentation theme: API reference, SDK guides and app manuals with built-in semantic search, cited answers, Markdown copies and llms.txt. |
| [App](themes/app/) | Developer Tools | Theme for a Mac and Windows app: the app’s own window as the hero, one feature per section, a price card, downloads with requirements, release notes and an FAQ. |
| [Generator](themes/generator/) | Developer Tools | Theme for a single-purpose generator tool: the working passphrase and password generator is the hero, followed by the method, privacy notes, preset uses and an FAQ. |
| [Blog](themes/blog/) | Blog | Editorial blog theme: a featured story, topic and author pages, long-form posts with a contents box, related stories and a newsletter form. |
| [Advisor](themes/advisor/) | Marketing | Financial advisory theme: a statement hero beside a menu of client situations, planning services, client questions and a clear route to an enquiry. |
| [IDE](themes/ide/) | Marketing | Theme for an AI code editor: an editor product shot, workflow bands from plan to ship, pricing, downloads, release notes, docs and a changelog. |
| [CLI](themes/cli/) | Developer Tools | Theme for a command-line tool that manages many Git repositories: a product home page with install and workflow guides, in English and French. |
| [Audio](themes/audio/) | Portfolio | Theme for a DJ, producer, band or label: latest release with a track-list player, tour dates, press kit and booking, in English and French. |
| [Science](themes/science/) | Developer Tools | Theme for a scientific or numerical library: a plotted hero figure, maths set in MathML, benchmarks shown with their method, reproducibility facts and a citation to copy. |
| [Payments](themes/payments/) | Developer Tools | Payments infrastructure theme: payment-tracking hero, ISO 20022 standards, developer API, global reach, security evidence and insights. |
| [Club](themes/club/) | Marketing | Sports club theme for cycling, running, boxing and more: sport pages, a combined weekly timetable, taster booking, membership, results and coaches. |
| [Accounting](themes/accounting/) | Marketing | Theme for a small accountancy practice: a services mega-menu, a home page with a sample filing diary, service pages with FAQs, pricing and contact. |
| [Opensource](themes/opensource/) | Developer Tools | Theme for an open-source project: a download hero with the app on screen, features in alternating bands, editions compared, downloads, release, contributors and sponsors. |
| [Specification](themes/specification/) | Documentation | Documentation theme for a parsing library: a code-terminal hero, guide and reference pages, a grouped FAQ, a contact form and an offline page. |
| [Platform](themes/platform/) | Developer Tools | Company and product-family theme: product cards and a family table on the home page, a long product page with a scored readout, and docs. |
| [Font](themes/font/) | Marketing | Typeface specimen theme: a navy hero, one row per weight and style, a right-to-left page for a second script and a prose page. |
| [Planner](themes/planner/) | Publication | Journal theme for short daily reflections: a featured entry with landscape photography, a page for each date and an archive grouped by topic. |
| [Security](themes/security/) | Developer Tools | Product theme for a passwordless security tool: a hero with the mark, bento feature cards, deep-dive articles, an FAQ and a download call to action. |
| [AI](themes/ai/) | Documentation | Documentation theme for an AI assistant: a collapsible section sidebar, a terminal demo on the landing page and an offline search and ask dialog. |
| [Data](themes/data/) | Developer Tools | In-browser validator theme: a three-column workspace with one paste field, a tabbed playground, a product home page and a contact form. |
| [Academic](themes/academic/) | Publication | Personal site theme for researchers and writers: articles, papers, talks, projects and playlists in one place, in English and French. |
| [Banking](themes/banking/) | Developer Tools | Bilingual theme for payment-file tools: a mega-menu with a language menu, a home page that leads with what gets rejected, reference pages and an app layout. |
| [Consulting](themes/consulting/) | Portfolio | Independent consultant theme: a hero that names the audience and the outcome, fixed-scope services, proof from a sample deliverable, a four-step process and one booking path. |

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

# Build the gallery and every theme into public/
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
