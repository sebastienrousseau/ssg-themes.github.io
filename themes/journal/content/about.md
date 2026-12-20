---
name: "Journal"
short_name: "Journal"
title: "Who maintains the logging library | Journal"
description: "Who writes Journal, the sample structured logging library, how its releases are numbered and where its source and API reference live."
keywords: "about, logging library, maintainers"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "About"
headline: "Who makes Journal"
lead: "A structured logging library for Rust, developed in public by a small team of maintainers."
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
## Who writes Journal?

Journal is maintained by the team at Example Co, a fictional company used
for this sample, together with outside contributors. The repository history
credits every person whose change was merged.

## Project facts

| | |
| :--- | :--- |
| **Language** | Rust |
| **Licence** | MIT |
| **Source** | [Journal source repository](https://example.com/your-library/source/) |
| **API reference** | [Journal API reference](https://example.com/your-library/api/) |
| **Questions** | The [contact page](/contact/) |
| **Vulnerabilities** | Reported privately, as the [security page](/security/) explains |

## How are releases numbered?

Journal uses Semantic Versioning. A minor release can add a sink, a format
or a field type; only a major release changes the record API. Each release
is described in the [changelog](/changelog/), and anything that needs work
on your side is covered in the [migration guide](/migration/).
