---
name: "Journal"
short_name: "Journal"
title: "Accessibility of the logging library site | Journal"
description: "How the Journal site is built and tested for accessibility, from its level tables and code samples to the menu, and how to report a barrier."
keywords: "accessibility, wcag, accessibility statement"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "accessibility"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibility"
headline: "How the Journal site stays accessible"
lead: "The site targets WCAG 2.2 level AA, with AAA colour contrast in both light and dark mode."
brand_name: "Journal"
brand_id: "your-library"
product_description: "A sample structured logging library: records are handed to a background thread through a ring buffer and written in the format you choose."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Source code"
package_url: "https://example.com/your-library/download/"
package_label: "Download"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "API reference"
manual_url: "https://example.com/your-library/manual/"
manual_label: "User manual"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Journal is free software under the MIT licence."
form_origin: "https://example.com"
nav_feature_1_anchor: "logging-off-the-calling-thread"
nav_feature_1_title: "Off-thread logging"
nav_feature_1_desc: "A ring buffer on the caller, formatting in the background."
nav_feature_2_anchor: "structured-output-formats"
nav_feature_2_title: "Output formats"
nav_feature_2_desc: "JSON, logfmt, OTLP and more, per record."
nav_feature_3_anchor: "redaction"
nav_feature_3_title: "Redaction"
nav_feature_3_desc: "Tokens and emails scrubbed before they are written."
nav_feature_4_anchor: "logs-for-ai-agents-over-mcp"
nav_feature_4_title: "MCP server"
nav_feature_4_desc: "Log files as tools for AI agents."
nav_start_desc: "Add the library and write a first record."
nav_guide_desc: "Records, levels, formats and build features."
nav_migration_desc: "Move over from another logging library."
nav_performance_desc: "What a log call costs on the calling thread."
footer_feature_1_anchor: "logging-off-the-calling-thread"
footer_feature_1_label: "Off-thread logging"
footer_feature_2_anchor: "structured-output-formats"
footer_feature_2_label: "Output formats"
footer_feature_3_anchor: "native-system-sinks"
footer_feature_3_label: "System sinks"
footer_feature_4_anchor: "redaction"
footer_feature_4_label: "Redaction"
footer_feature_5_anchor: "opentelemetry-export"
footer_feature_5_label: "OpenTelemetry export"
footer_feature_6_anchor: "logs-for-ai-agents-over-mcp"
footer_feature_6_label: "MCP server"
---
## What does the site do for readers?

- Code samples, such as the first structured record on the
  [getting-started page](/getting-started/), are text you can copy and
  enlarge, not images.
- The level and build-feature tables in the [API guide](/guide/) are real
  tables with header cells, so a screen reader announces each column.
- A skip link leads past the menu to the main content, and each page has a
  single main landmark and headings in order.
- The menu opens with the keyboard, and every link inside it also works with
  JavaScript turned off.
- Text and controls meet the AAA contrast ratios in light and dark mode, and
  every touch target is at least 44 by 44 CSS pixels.
- Pages reflow down to a width of 320 CSS pixels without sideways scrolling.

## How is this tested?

Every build of the theme gallery runs automated checks for contrast, target
size, heading order, landmarks, reflow and accessible names on each page. A
failure stops the release.

## Found a barrier?

Tell the maintainers through the [contact page](/contact/) or at
hello@example.com. Name the page and describe what stopped you; you will get
an answer.
