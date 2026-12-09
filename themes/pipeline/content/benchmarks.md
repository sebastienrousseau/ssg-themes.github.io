---
name: "Your Pipeline"
author: "Your Name"
author_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Released under the MIT licence."
tagline: "A fast, memory-safe content pipeline that turns Markdown and templates into minified HTML."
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
title: "Benchmarks | Your Pipeline"
description: "Measured timings for each stage on a typical documentation page."
eyebrow: "Performance"
headline: "Benchmarks"
lead: "Measured timings for each stage on a typical documentation page."
permalink: "https://example.com/benchmarks/"
---

## Results

| Stage | Median time |
| :--- | ---: |
| Parse Markdown and front matter | 4.2 µs |
| Render the template | 12.5 µs |
| Minify HTML | 8.1 µs |
| Whole page, end to end | 28.0 µs |

## Method

Each figure is the median of repeated runs on one documentation page, measured with a statistical benchmark harness on a laptop. Your numbers will differ; run the benchmarks yourself to compare.
