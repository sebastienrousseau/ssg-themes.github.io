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
title: "Supported input and output formats | Pipeline"
description: "The input Pipeline reads, CommonMark with extensions, YAML front matter and cached templates, and the minified HTML5 it writes for every page."
eyebrow: "Reference"
headline: "Input and output formats"
lead: "The input formats the pipeline reads, and the output it writes for every page."
permalink: "https://example.com/formats/"
---

## Input

| Format | What is supported |
| :--- | :--- |
| Markdown | CommonMark, tables, footnotes, strikethrough, task lists |
| Front matter | YAML between `---` fences at the top of a file |
| Templates | Layouts, partials and helpers, compiled once and cached |

## Output

Every page is written as minified HTML5 with escaped metadata in its head. A table of contents can be generated from the page's headings.

```yaml
---
title: "Hello"
layout: "page"
---
```
