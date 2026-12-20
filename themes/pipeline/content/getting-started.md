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
layout: "page"
title: "Install Pipeline and build a first site | Pipeline"
description: "Check the toolchain, add the Pipeline library or install its command-line tool, then create, build and preview your first site on your own machine."
eyebrow: "Guide"
headline: "Build your first site"
lead: "Install the command or add the library, then build and preview a site."
permalink: "https://example.com/getting-started/"
---

## 1. Requirements

You need a recent stable toolchain. The minimum supported version is checked when you build.

## 2. Install

Add the library to your project:

```toml
[dependencies]
pipeline = "1.0"
```

Or install the command-line tool:

```bash
cargo install pipeline-cli --locked
```

## 3. Build a site

```bash
pipeline new docs && cd docs
pipeline build --content content --output public --minify
pipeline serve --port 8000
```

Open `http://127.0.0.1:8000/` in your browser to preview the result. Next, read about the [supported formats](../formats/) or the [architecture](../architecture/).
