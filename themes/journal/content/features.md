---
name: "Your library"
short_name: "Your library"
title: "Features | Your library"
description: "What Your library does: off-thread logging, structured output formats, system sinks, redaction, OpenTelemetry export, an MCP server and command-line tools."
keywords: "structured logging, output formats, redaction, opentelemetry, mcp"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What Your library does"
lead: "Each section below is one part of the library and what it is for."
nav_features: "true"
brand_name: "Your library"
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
licence_note: "Your library is free software under the MIT licence."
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
## Logging off the calling thread

A log call checks the level, copies the record into a fixed-size ring buffer
and returns. A background thread drains the buffer, formats each record and
does the I/O, so a slow disk never blocks the caller.

## Structured output formats

Each record carries typed attributes and is written as JSON, NDJSON, logfmt,
OTLP, the Common Log Format or another supported format, chosen per record
or once for the whole program.

## Native system sinks

On macOS records go to the unified log, on Linux to journald, and elsewhere
to standard output. Files and custom sinks are one builder call away.

## Redaction

Card numbers, bearer tokens, email and IP addresses are replaced with
`[REDACTED]` before a record reaches any sink. Add your own patterns for
anything else.

## OpenTelemetry export

The exporter batches records and sends them over OTLP/HTTP to a local
OpenTelemetry Collector, which forwards them to the backend you run.

## Logs for AI agents over MCP

An MCP server exposes log files as tools: tail, filter, search and
summarise, over stdio or HTTP.

## Command-line tools

`your-library` filters and converts log files, and `your-library-report`
summarises them by level and component.
