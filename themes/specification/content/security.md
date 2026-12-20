---
name: "Specification"
short_name: "Specification"
author: "Your Name"
language: "en-GB"
locale: "en_GB"
theme_color: "#22242f"
img_origin: "https://cloudcdn.pro"
form_origin: "https://example.com"
org_type: "Organization"
org_name: "Your Organisation"
org_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Released under the MIT licence."
tagline: "A small, well-tested library that reads document metadata and hands back typed values, with a command-line tool for scripts and CI."
software_name: "yourlib"
software_language: "Rust"
software_runtime: "Rust 1.85 or newer"
software_repo: "https://example.com/yourlib"
software_version: "1.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Formats"
nav_1_url: "/formats/"
nav_2_label: "Reference"
nav_2_url: "/reference/"
nav_3_label: "Security"
nav_3_url: "/security/"
nav_4_label: "FAQ"
nav_4_url: "/faqs/"
nav_cta_label: "Get started"
nav_cta_url: "/getting-started/"
foot_a_title: "Documentation"
foot_a_1_label: "Getting started"
foot_a_1_url: "/getting-started/"
foot_a_2_label: "Supported formats"
foot_a_2_url: "/formats/"
foot_a_3_label: "API and CLI reference"
foot_a_3_url: "/reference/"
foot_a_4_label: "Frequently asked questions"
foot_a_4_url: "/faqs/"
foot_b_title: "Project"
foot_b_1_label: "About"
foot_b_1_url: "/about/"
foot_b_2_label: "Changelog"
foot_b_2_url: "/changelog/"
foot_b_3_label: "Security"
foot_b_3_url: "/security/"
foot_b_4_label: "Contact"
foot_b_4_url: "/contact/"
foot_c_title: "Legal"
foot_c_1_label: "Privacy"
foot_c_1_url: "/privacy/"
foot_c_2_label: "RSS feed"
foot_c_2_url: "/rss.xml"
foot_c_3_label: "Sitemap"
foot_c_3_url: "/sitemap.xml"
title: "Security notes: limits and testing for untrusted files"
description: "How Specification keeps reading untrusted files safe: default limits on depth, keys and size, the tests it runs, and how to report a problem."
keywords: "document metadata, front matter parser, yaml, toml, json, library, cli"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
slug: "security"
banner: "https://cloudcdn.pro/stocks/images/corporate-finance-1200.webp"
banner_alt: "Specification documentation"
eyebrow: "Security"
headline: "Security notes"
lead: "Bounded work and continuous testing on every parser."
category: "Documentation"
changefreq: "monthly"
priority: "0.7"
schema_type: "WebPage"
---

Specification is written to read files you did not write. This page lists what it does to keep that safe.

## Bounded work

| Limit | Default | What it stops |
| --- | --- | --- |
| Maximum depth | 16 | Deeply nested values that exhaust the stack |
| Maximum keys | 256 | Very wide maps that exhaust memory |
| Maximum header size | 64 KiB | Oversized headers |

## Testing

- Unit tests for every public function.
- Property tests that round-trip random values through every format.
- Fuzz tests that run continuously against each parser.

## Reporting a problem

Please report a vulnerability privately through the [contact page](/contact/). We reply within two working days.
