<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/static-site-generator/v1/logos/static-site-generator.svg" alt="SSG Themes logo" width="128" />
</p>

<h1 align="center">SSG Themes</h1>

<p align="center">
  Thirty free, bilingual website themes for Static Site Generator, each with a live demo.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/ssg-themes.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/ssg-themes.github.io/build.yml?branch=main&style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/ssg-themes.github.io/releases"><img src="https://img.shields.io/github/v/release/sebastienrousseau/ssg-themes.github.io?style=for-the-badge&color=fc8d62&logo=github" alt="Registry" height="28" /></a>
  <a href="https://themes.static-site-generator.com/"><img src="https://img.shields.io/badge/docs-gallery-66c2a5?style=for-the-badge&labelColor=555555&logo=cloudflare" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/ssg-themes.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/ssg-themes.github.io?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE-MIT"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/ssg-0.0.77-93450a.svg?style=for-the-badge&logo=rust" alt="Built with ssg 0.0.77" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/static-site-generator/v1/images/demo-themes-0.0.8.webp" alt="The gallery: its A to Z list, the list filtered by category, and the pages of three themes" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): download one theme, or clone all of them
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): build the gallery and open it

**The SSG Themes ecosystem**

- [The SSG Themes ecosystem](#the-ssg-themes-ecosystem): the thirty themes, A to Z

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what every theme does
- [Ecosystem comparison](#ecosystem-comparison): why there is no matrix
- [Benchmarks](#benchmarks): headline numbers; method at [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md)
- [Features](#features): the gallery and the themes
- [Configuration](#configuration): the files that set up a theme
- [Examples](#examples): the live demos

**Operational**

- [When not to use SSG Themes](#when-not-to-use-ssg-themes): limitations
- [Development](#development): make targets, gates, CI
- [Security](#security): what each page allows
- [Documentation](#documentation): all reference docs
- [Stability guarantees](#stability-guarantees): versions, addresses, minimum generator
- [License](#license)

---

## Install

### As a Static Site Generator theme

Each theme is one folder. Download it from its page in the
[gallery](https://themes.static-site-generator.com/), or by name:

```bash
curl -LO https://themes.static-site-generator.com/downloads/blog.zip
unzip blog.zip -d themes
```

Every theme is also published as `.tar.gz` at the same address.

### All thirty

```bash
git clone https://github.com/sebastienrousseau/ssg-themes.github.io.git
```

---

## Requirements

- [Static Site Generator](https://static-site-generator.com/) (`ssg`) to build
  one theme. Its page names the oldest version it needs, from 0.0.50 to 0.0.77.
- The exact `ssg` in [`.github/ssg-version`](.github/ssg-version) to build the
  gallery. The build stops on any other version.
- Python 3.12 or later and `make`, for the gallery build. Standard library only.
- Node.js 22, for the browser tests only.

CI builds on Linux. A built theme is plain HTML, CSS and JavaScript, so any
static host serves it.

---

## Quick Start

```bash
cargo install ssg --version "$(cat .github/ssg-version)"
make build
make preview
```

`make build` writes every demo and the gallery to `public/`. `make preview`
serves them at <http://127.0.0.1:8099/>. To build one theme, name it:
`make build-blog`.

---

## The SSG Themes ecosystem

Each theme is made for one kind of site and named after it. The links open a
theme's page, with its pictures, colours, tags, live demo and downloads. The
table is written from each `theme.json` by `scripts/gallery_cards.py`.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [Academic](https://themes.static-site-generator.com/themes/academic/) | A personal site for researchers and writers. Articles, papers, talks, projects and playlists sit in one place, in English and French. | Researcher and author profile |
| [Accounting](https://themes.static-site-generator.com/themes/accounting/) | A site for a small accounting firm. It has a services menu, a sample tax diary, service pages with answers, prices and a contact page. | Small-business accountancy practice website |
| [Advisor](https://themes.static-site-generator.com/themes/advisor/) | A site for a financial planner. A bold opening sits beside common client needs, then services, client questions and a clear way to get in touch. | Financial planning practice website |
| [AI](https://themes.static-site-generator.com/themes/ai/) | Docs for an AI assistant. It has a folding side menu, a terminal demo on the home page and a search box that works offline. | AI assistant documentation |
| [App](https://themes.static-site-generator.com/themes/app/) | A site for a Mac and Windows app. The app’s window leads, then one feature per section, a price card, downloads, release notes and answers. | Desktop app download website |
| [Audio](https://themes.static-site-generator.com/themes/audio/) | A site for a DJ, band or label. It has the latest release with a track player, tour dates, a press kit and booking, in English and French. | Musician, DJ, band or label website |
| [Banking](https://themes.static-site-generator.com/themes/banking/) | A site for tools that check payment files, in two languages. The home page leads with what gets rejected, then reference pages and an app view. | Clearing-file validation website |
| [Blog](https://themes.static-site-generator.com/themes/blog/) | A magazine-style blog. It has a lead story, topic and author pages, long posts with a contents box, related stories and a sign-up form. | Editorial magazine and blog |
| [CLI](https://themes.static-site-generator.com/themes/cli/) | A site for a command-line tool that manages many Git repos. A product home page leads to install and workflow guides, in English and French. | Repository management CLI website |
| [Club](https://themes.static-site-generator.com/themes/club/) | A site for a sports club: cycling, running, boxing and more. It has a page per sport, one weekly timetable, taster booking, membership, results and coaches. | Sports club website |
| [Consulting](https://themes.static-site-generator.com/themes/consulting/) | A site for an independent consultant. It names who you help and what they get. Then come fixed-price services, sample proof, a four-step process and one way to book. | Independent consultant or advisory practice |
| [Dashboard](https://themes.static-site-generator.com/themes/dashboard/) | An admin dashboard with a side menu, key number tiles, SVG charts, tables you can sort, a detail panel and a settings page. | Admin and operations dashboard |
| [Data](https://themes.static-site-generator.com/themes/data/) | A site for a tool that checks contact data in the browser. It has a three-column workspace with one paste box, a tabbed test area, a home page and a contact form. | Contact-data validation website |
| [Docs](https://themes.static-site-generator.com/themes/docs/) | Docs for an API, a library or an app. Reference pages, guides and manuals come with built-in search, answers that cite their source, Markdown copies and llms.txt. | API, library and app documentation with built-in search |
| [Ecommerce](https://themes.static-site-generator.com/themes/ecommerce/) | A shop for furniture and homeware. It has collection filters, product pages with size and care notes, a demo basket and clear delivery terms. | Furniture and homeware storefront |
| [Font](https://themes.static-site-generator.com/themes/font/) | A specimen site for a typeface. A navy hero leads to one row per weight and style, a right-to-left page for a second script and a page of text. | Typeface specimen website |
| [Generator](https://themes.static-site-generator.com/themes/generator/) | A site for a one-job tool. The working password and passphrase generator comes first, then how it works, privacy notes, presets and answers. | Single-purpose online generator tool |
| [IDE](https://themes.static-site-generator.com/themes/ide/) | A site for an AI code editor. It shows the editor, then the steps from plan to ship, prices, downloads, release notes, docs and a changelog. | AI code editor or IDE website |
| [Investment](https://themes.static-site-generator.com/themes/investment/) | A site for a private equity firm. It shows what the firm backs, a sample portfolio, the team, insights and responsible investing, with every figure marked as a sample. | Private equity firm website |
| [Opensource](https://themes.static-site-generator.com/themes/opensource/) | A site for an open-source project. A download hero shows the app, then features in bands, editions side by side, downloads, releases, contributors and sponsors. | Open-source project website |
| [Payments](https://themes.static-site-generator.com/themes/payments/) | A site for a payments company. It covers payment tracking, ISO 20022 standards, a developer API, global reach, security proof and insights. | Payments-infrastructure website |
| [Planner](https://themes.static-site-generator.com/themes/planner/) | A journal for short daily notes. It has a lead entry with a landscape photo, a page for each date and an archive sorted by topic. | Personal productivity journal |
| [Platform](https://themes.static-site-generator.com/themes/platform/) | A site for a company with a family of products. The home page has product cards and a family table, then a long product page with a score, and docs. | Developer platform evidence site |
| [Portfolio](https://themes.static-site-generator.com/themes/portfolio/) | A portfolio for a creative director. It uses ivory and antique gold, golden-ratio proportions and case studies led by photos. | Creative direction portfolio |
| [Product](https://themes.static-site-generator.com/themes/product/) | A launch page for things you can hold. It walks through the product and turns specs into benefits, then shows finishes, models, tech specs and a pre-order form. | Physical product launch page |
| [Research](https://themes.static-site-generator.com/themes/research/) | A site for essays and research in blue-hour colours. It has a calm reading column, citation cards, dated corrections, tag pages and room for long notes. | Research and essay publication |
| [SaaS](https://themes.static-site-generator.com/themes/saas/) | A marketing site for a SaaS product. It has a hero, a tabbed tour, a feature grid and a price table with a monthly and yearly switch. | SaaS workspace marketing site |
| [Science](https://themes.static-site-generator.com/themes/science/) | A site for a science or maths library. A plotted chart leads, then maths in MathML, benchmarks with their method, facts to rerun the results and a citation to copy. | Scientific or numerical library website |
| [Security](https://themes.static-site-generator.com/themes/security/) | A site for a passwordless security tool. It has a hero with the mark, feature cards, in-depth articles, answers and a download button. | Command approval tool website |
| [Specification](https://themes.static-site-generator.com/themes/specification/) | Docs for a parsing library. A code terminal leads, then guide and reference pages, grouped answers, a contact form and an offline page. | Metadata parser documentation |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Languages | English and French pages in every theme, linked to each other | Available |
| Colour | Light and dark, from the reader's system setting or a button | Available |
| Contrast | Text at 7:1 or more, as WCAG 1.4.6 asks (4.5:1 for large text) | Checked in CI |
| Keyboard | Every focus stop is visible and uncovered at seven widths | Checked in CI |
| Privacy | No analytics, no cookies, no web fonts | Checked in CI |
| Search | A built-in index, read in the browser | Available |
| Machine reading | JSON-LD, `llms.txt`, `agents.txt` and a sitemap per theme | Checked in CI |
| Other languages | Any locale `ssg` builds; the texts are yours to translate | Not included |

---

## Ecosystem comparison

There is no matrix here. Themes for other generators use other template
languages, so none of them can replace one of these, and this project has not
measured them. To compare the thirty themes with each other, use the
[gallery](https://themes.static-site-generator.com/), which filters by
category, tag and colour.

---

## Benchmarks

Measured on the 0.0.8 build by the gates in this repository.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Gallery home page, HTML, CSS and JavaScript | 15.0 KB | gzip level 9 |
| Theme page in the gallery, heaviest of 60 | 10.6 KB | gzip level 9 |
| Theme home page, median of 30 | 10.0 KB | gzip level 9 |
| Theme home page, heaviest (Academic) | 59.4 KB | gzip level 9 |
| Colour pairs that pass AAA contrast | 1318 of 1318 | `scripts/contrast.py` |
| Full build, 778 pages | 37 s | Ryzen AI 9 HX 370, Linux |

See [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) for methodology and full results.

---

## Features

- **A gallery you can search.** Themes are listed A to Z. Words, a category, a
  tag and a colour narrow the list, and the address keeps the choice.
- **A page for every theme.** It shows the theme on a wide screen, in dark mode
  and on a phone. It also shows its main elements, each linked to that place in the demo.
- **Categories that do not overlap.** A theme has exactly one. The list is in
  [`config/taxonomy.json`](config/taxonomy.json).
- **Tags with evidence.** A tag is read from the built demo by a rule, never
  typed in. A theme tagged "Pricing" has a price table.
- **Colours that are measured.** Each palette is taken from the painted home page.
- **Pages that work without JavaScript.** Scripts add search, menus and filters.

---

## Configuration

| File | Sets |
| :--- | :--- |
| `themes/<name>/ssg.toml` | Site name, address, languages and folders |
| `themes/<name>/content/` | The pages, in English and French |
| `themes/<name>/_layouts/` | The templates, styles and scripts |
| `themes/<name>/theme.json` | What the gallery says: category, description, elements |
| `themes/<name>/theme.toml` | Theme metadata, and the page budget of a site-tier theme |
| [`wrangler.jsonc`](wrangler.jsonc) | Where the gallery is hosted |

Set `base_url` in the theme's `ssg.toml` to your own address before you publish.

---

## Examples

Every theme is a working example: its `content/` folder is the source of its
live demo. Three to start with:

- [Blog](https://themes.static-site-generator.com/blog/), from [`themes/blog`](themes/blog/)
- [Docs](https://themes.static-site-generator.com/docs/), from [`themes/docs`](themes/docs/)
- [Ecommerce](https://themes.static-site-generator.com/ecommerce/), from [`themes/ecommerce`](themes/ecommerce/)

---

## When not to use SSG Themes

- **With another generator.** The layouts are written for `ssg`.
- **When pages must change per visitor.** The output is static. Forms, sign-in
  and payment need a service of your own. The basket in Ecommerce is a demo.
- **As proof of WCAG AAA conformance.** The gates cover what software can
  check. Conformance also needs a person to review your own content.
- **For a photographer's portfolio.** No theme is made for one yet. Portfolio and
  Audio lead with photographs and are the closest.

---

## Development

```bash
make build              # every theme and the gallery into public/
make test               # unit tests
make check              # every gate except Lighthouse
make check-lighthouse   # Lighthouse, mobile and desktop
```

Each gate prints how much it measured, so one that stops testing shows as a
lower count. CI runs them all on every pull request and deploys a preview.
[DEVELOPMENT.md](DEVELOPMENT.md) explains each one, and
[CONTRIBUTING.md](CONTRIBUTING.md) how to propose a change.

---

## Security

- Every page carries a Content Security Policy that refuses inline scripts.
- Stylesheets and scripts carry SHA-384 integrity hashes, recomputed in CI.
- Demos load pictures and video from cloudcdn.pro and nothing from any other host.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

- [Architecture](docs/ARCHITECTURE.md): how a theme becomes a demo and a page
- [Policies](docs/POLICIES.md): versions, the minimum generator, dependencies
- [Benchmarks](docs/BENCHMARKS.md): how the numbers are measured
- [Website runbook](docs/WEBSITE-RUNBOOK.md): hosting, deployment and checks
- [Changelog](CHANGELOG.md) and [release notes](releases/)
- [Governance](GOVERNANCE.md) and [support](SUPPORT.md)

---

## Stability guarantees

- Versions rise by 0.0.1. A release is a signed tag.
- A theme's address stays. When a theme is retired, its pages redirect to the
  closest one.
- The minimum `ssg` of a theme is the `min_ssg_version` in its `theme.json`. A
  change to it is listed in the changelog.
- Class names and template variables may change between releases. Keep your copy
  of a theme in your own repository.

[`docs/POLICIES.md`](docs/POLICIES.md) has the detail.

---

## License

Licensed under either of [Apache-2.0](LICENSE-APACHE) or [MIT](LICENSE-MIT), at
your option. The themes in `themes/` are MIT.
