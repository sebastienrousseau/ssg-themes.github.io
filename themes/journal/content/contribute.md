---
name: "Journal"
short_name: "Journal"
title: "Contributing code, sinks and docs | Journal"
description: "How to contribute to Journal: discussing a new sink or format first, the checks every pull request passes, commit style and the licence."
keywords: "contribute, pull request, open source"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contributing"
headline: "Help build Journal"
lead: "Bug reports, new sinks, redaction patterns and documentation fixes are all welcome."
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
## Start with an issue

For a new sink, output format or redaction pattern, open an issue first and
describe the system you want to write to. The maintainers can then tell you
whether it belongs in the library or in a separate crate.

## Checks on every pull request

1. Code is formatted and the linter is clean.
2. All tests pass, including the examples in the documentation.
3. A change to the engine passes the concurrency model checker.
4. New behaviour has a test that fails without the change.
5. Every public item is documented.

## Commit messages

Use Conventional Commits, such as `feat(sink): add syslog over TCP`, with an
imperative subject of 50 characters or fewer.

## Licence

Journal is under the MIT licence, and contributions are accepted under the
same licence.
