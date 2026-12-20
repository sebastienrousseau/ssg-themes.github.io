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
title: "API and command reference | Pipeline"
description: "The Pipeline library entry points, from Pipeline::new to build, and the new, build and serve commands of its command-line tool, with what each one does."
eyebrow: "Reference"
headline: "API and command reference"
lead: "The library entry points and the commands of the command-line tool, in one place."
permalink: "https://example.com/api/"
---

## Library

| Item | Purpose |
| :--- | :--- |
| `Pipeline::new()` | Creates a pipeline with the default stages |
| `with_toc()` | Adds a table of contents built from headings |
| `build(input, output)` | Processes every file under `input` |

## Commands

| Command | What it does |
| :--- | :--- |
| `pipeline new <name>` | Creates a new site |
| `pipeline build` | Builds the site into `public/` |
| `pipeline serve` | Serves the built site locally |
