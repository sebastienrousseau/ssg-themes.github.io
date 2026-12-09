---
name: "Your library"
short_name: "Your library"
title: "Frequently asked questions | Your library"
description: "Answers about Your library: crashes, sinks, existing log calls, AI agents and the licence."
keywords: "faq, structured logging, mcp"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Frequently asked questions"
lead: "Short answers first; the other pages have the detail."
nav_faqs: "true"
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
## What is Your library?

A free, open-source structured logging library for Rust that formats and writes records on a background thread.

## Can a crash lose records?

Records still in the ring buffer when the process aborts are lost. Dropping the guard returned by init flushes them on a normal exit.

## Where do my records go?

To the unified log on macOS, journald on Linux and standard output elsewhere, unless you choose another sink.

## Can I keep my existing log calls?

Yes. Bridges forward calls made through the common logging facades, so existing code keeps working.

## Can an AI agent read my logs?

Yes, through the MCP server, which exposes log files as tools over stdio or HTTP.

## What does it cost, and under which licence?

Nothing. Your library is free software under the MIT licence.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is Your library?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A free, open-source structured logging library for Rust that formats and writes records on a background thread."
      }
    },
    {
      "@type": "Question",
      "name": "Can a crash lose records?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Records still in the ring buffer when the process aborts are lost. Dropping the guard returned by init flushes them on a normal exit."
      }
    },
    {
      "@type": "Question",
      "name": "Where do my records go?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "To the unified log on macOS, journald on Linux and standard output elsewhere, unless you choose another sink."
      }
    },
    {
      "@type": "Question",
      "name": "Can I keep my existing log calls?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Bridges forward calls made through the common logging facades, so existing code keeps working."
      }
    },
    {
      "@type": "Question",
      "name": "Can an AI agent read my logs?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, through the MCP server, which exposes log files as tools over stdio or HTTP."
      }
    },
    {
      "@type": "Question",
      "name": "What does it cost, and under which licence?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Nothing. Your library is free software under the MIT licence."
      }
    }
  ]
}
</script>
