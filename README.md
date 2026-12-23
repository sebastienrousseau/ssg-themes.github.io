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
| [Research](themes/research/) | Publication | A site for essays and research in blue-hour colours. It has a calm reading column, citation cards, dated corrections, tag pages and room for long notes. |
| [Product](themes/product/) | Marketing | A launch page for things you can hold. It walks through the product and turns specs into benefits, then shows finishes, models, tech specs and a pre-order form. |
| [Dashboard](themes/dashboard/) | Developer Tools | An admin dashboard with a side menu, key number tiles, SVG charts, tables you can sort, a detail panel and a settings page. |
| [Investment](themes/investment/) | Marketing | A site for a private equity firm. It shows what the firm backs, a sample portfolio, the team, insights and responsible investing, with every figure marked as a sample. |
| [Ecommerce](themes/ecommerce/) | Marketing | A shop for furniture and homeware. It has collection filters, product pages with size and care notes, a demo basket and clear delivery terms. |
| [Portfolio](themes/portfolio/) | Portfolio | A portfolio for a creative director. It uses ivory and antique gold, golden-ratio proportions and case studies led by photos. |
| [SaaS](themes/saas/) | Marketing | A marketing site for a SaaS product. It has a hero, a tabbed tour, a feature grid and a price table with a monthly and yearly switch. |
| [Docs](themes/docs/) | Documentation | Docs for an API, a library or an app. Reference pages, guides and manuals come with built-in search, answers that cite their source, Markdown copies and llms.txt. |
| [App](themes/app/) | Developer Tools | A site for a Mac and Windows app. The app’s window leads, then one feature per section, a price card, downloads, release notes and answers. |
| [Generator](themes/generator/) | Developer Tools | A site for a one-job tool. The working password and passphrase generator comes first, then how it works, privacy notes, presets and answers. |
| [Blog](themes/blog/) | Blog | A magazine-style blog. It has a lead story, topic and author pages, long posts with a contents box, related stories and a sign-up form. |
| [Advisor](themes/advisor/) | Marketing | A site for a financial planner. A bold opening sits beside common client needs, then services, client questions and a clear way to get in touch. |
| [IDE](themes/ide/) | Marketing | A site for an AI code editor. It shows the editor, then the steps from plan to ship, prices, downloads, release notes, docs and a changelog. |
| [CLI](themes/cli/) | Developer Tools | A site for a command-line tool that manages many Git repos. A product home page leads to install and workflow guides, in English and French. |
| [Audio](themes/audio/) | Portfolio | A site for a DJ, band or label. It has the latest release with a track player, tour dates, a press kit and booking, in English and French. |
| [Science](themes/science/) | Developer Tools | A site for a science or maths library. A plotted chart leads, then maths in MathML, benchmarks with their method, facts to rerun the results and a citation to copy. |
| [Payments](themes/payments/) | Developer Tools | A site for a payments company. It covers payment tracking, ISO 20022 standards, a developer API, global reach, security proof and insights. |
| [Club](themes/club/) | Marketing | A site for a sports club: cycling, running, boxing and more. It has a page per sport, one weekly timetable, taster booking, membership, results and coaches. |
| [Accounting](themes/accounting/) | Marketing | A site for a small accounting firm. It has a services menu, a sample tax diary, service pages with answers, prices and a contact page. |
| [Opensource](themes/opensource/) | Developer Tools | A site for an open-source project. A download hero shows the app, then features in bands, editions side by side, downloads, releases, contributors and sponsors. |
| [Specification](themes/specification/) | Documentation | Docs for a parsing library. A code terminal leads, then guide and reference pages, grouped answers, a contact form and an offline page. |
| [Platform](themes/platform/) | Developer Tools | A site for a company with a family of products. The home page has product cards and a family table, then a long product page with a score, and docs. |
| [Font](themes/font/) | Marketing | A specimen site for a typeface. A navy hero leads to one row per weight and style, a right-to-left page for a second script and a page of text. |
| [Planner](themes/planner/) | Publication | A journal for short daily notes. It has a lead entry with a landscape photo, a page for each date and an archive sorted by topic. |
| [Security](themes/security/) | Developer Tools | A site for a passwordless security tool. It has a hero with the mark, feature cards, in-depth articles, answers and a download button. |
| [AI](themes/ai/) | Documentation | Docs for an AI assistant. It has a folding side menu, a terminal demo on the home page and a search box that works offline. |
| [Data](themes/data/) | Developer Tools | A site for a tool that checks contact data in the browser. It has a three-column workspace with one paste box, a tabbed test area, a home page and a contact form. |
| [Academic](themes/academic/) | Publication | A personal site for researchers and writers. Articles, papers, talks, projects and playlists sit in one place, in English and French. |
| [Banking](themes/banking/) | Developer Tools | A site for tools that check payment files, in two languages. The home page leads with what gets rejected, then reference pages and an app view. |
| [Consulting](themes/consulting/) | Portfolio | A site for an independent consultant. It names who you help and what they get. Then come fixed-price services, sample proof, a four-step process and one way to book. |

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
