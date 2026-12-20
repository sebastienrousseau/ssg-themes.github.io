---
title: "Record types, rules and CLI docs | Workspace"
description: "The record types Workspace knows, the rules each one enforces, and the commands that run the same checks from a terminal or a CI job."
keywords: "documentation, rules, record types, command line"
layout: "page"
eyebrow: "Developers"
headline: "Workspace documentation"
lead: "The record types, the rules they enforce and how to run them."
author: "SSG Theme Suite"
date: "2026-12-08"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
name: "Workspace"
short_name: "Workspace"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
copyright_year: "2026"
form_origin: "https://example.com"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
brand_name: "Workspace"
site_origin: "https://example.com"
image_origin: "https://cloudcdn.pro"
form_host: "https://example.com"
form_action: "https://example.com/forms/contact"
social_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
social_image_alt: "An abstract network of connected points of light"
icon_url: ""
touch_icon_url: ""
logo_url: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
org_description: "A sample in-browser validator for structured records: check a record, look up its type, export the findings."
repo_url: "https://example.com/source"
bookmark_key: "yourapp:bookmarks"
cta_label: "Check a record"
panel1_url: "/docs/"
panel1_title: "Documentation"
panel1_desc: "The rules, the record types and the command line."
panel2_url: "/playground/"
panel2_title: "Playground"
panel2_desc: "Generate a sample record and look up a status code."
panel3_url: "/faq/"
panel3_title: "Questions"
panel3_desc: "What it checks, what it keeps, what it costs."
panel4_url: "/deadline/"
panel4_title: "Rule change"
panel4_desc: "The new required field, and when it applies."
footer1_title: "Solutions"
footer1_links: "<li><a href=\"/workspace/\">Check a record</a></li><li><a href=\"/deadline/\">Rule change readiness</a></li><li><a href=\"/playground/\">Generate a sample record</a></li><li><a href=\"/solutions/\">All solutions</a></li>"
footer2_title: "Developers"
footer2_links: "<li><a href=\"/docs/\">Documentation</a></li><li><a href=\"/faq/\">Frequently asked questions</a></li><li><a href=\"https://example.com/source\" rel=\"noopener noreferrer\">Source</a></li>"
footer3_title: "About us"
footer3_links: "<li><a href=\"/about/\">Who builds it</a></li><li><a href=\"/innovation/\">What we are building</a></li><li><a href=\"/news/\">News and releases</a></li><li><a href=\"/contact/\">Contact us</a></li>"
footer4_title: "Why trust it"
footer4_links: "<li><a href=\"/legal/\">Legal and privacy</a></li><li><a href=\"/faq/\">How it handles your data</a></li>"
footer5_title: "Subscribe"
footer5_links: "<li><a href=\"/rss.xml\">RSS</a></li><li><a href=\"/atom.xml\">Atom</a></li><li><a href=\"/sitemap.xml\">Sitemap</a></li>"
assurance1: "<strong>Your records never leave your machine.</strong> The app runs inside your tab, and there is no service behind it that could receive what you paste."
assurance2: "<strong>Every finding cites its rule.</strong> Each answer names the rule and the field it came from, so it can be checked rather than taken on trust."
assurance3: "<strong>Open source, permissively licensed.</strong> MIT, with no account, API key or licence server."
footer_status: "Workspace 1.0 · MIT"
copyright_url: "https://example.com/"
copyright_holder: "Example Co"
legal_note: "Sample content under the MIT licence. <a href=\"/legal/\">Legal and privacy</a>."
nav_docs: "true"
---

## Record types

| Type | Required fields |
| --- | --- |
| `order.v2` | `id`, `customer`, `lines`, `total` |
| `invoice.v1` | `id`, `order`, `amount`, `due` |
| `customer.v3` | `id`, `name`, `email` |

## Rules

- **TYPE-001**: the record names a known type.
- **FIELD-001**: every field the type requires is present.

## Command line

```console
$ yourapp check records/
3 records, 0 findings
```
