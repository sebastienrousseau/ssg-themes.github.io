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
title: "Architecture: three replaceable stages | Pipeline"
description: "How Pipeline runs every page through three stages, process, render and generate, each behind a trait you can replace, and how it shares work across threads."
eyebrow: "Design"
headline: "Architecture"
lead: "Three stages behind traits, run in order for every page, and safe to share between threads."
permalink: "https://example.com/architecture/"
---

## The three stages

1. **Process content**: read the file, extract front matter and parse Markdown.
2. **Render templates**: apply the page's layout from the compiled cache.
3. **Generate HTML**: verify, minify and write the page.

Each stage is a trait, so you can replace one without touching the others.

```text
content/*.md -> process -> render -> generate -> public/*.html
```

## Concurrency

Stages are safe to share between threads. Templates compile once and are read concurrently.
