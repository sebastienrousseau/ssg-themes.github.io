---
title: "The Your library suite: three packages, one version | Your library"
description: "The core library, an MCP server and an LSP server, released together at one version."
keywords: "library suite, MCP server, LSP server, bank statements"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/statement/ecosystem/"
permalink: "https://example.com/ecosystem/"
name: "Your library"
short_name: "Your library"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "The suite"
headline: "The Your library suite: three packages, one version"
subtitle: "Every member calls the core's services facade and ships its version."
last_reviewed: "2026-12-08"
banner_alt: "Printed charts, a pen and a tablet on a meeting-room table"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
brand_name: "Your library"
site_origin: "https://example.com"
social_image: "https://cloudcdn.pro/stocks/images/corporate-finance-1200.webp"
social_image_alt: "Printed charts, a pen and a tablet on a meeting-room table"
publisher_type: "Organization"
publisher_name: "Example Co"
publisher_url: "https://example.com/"
app_id: "app"
app_description: "A sample library, CLI and REST API that read ISO 20022 camt.052, camt.053 and camt.054 bank statements, find entries by return reason code and generate reversing entries validated against the ISO 20022 XSD."
app_language: "Python"
app_license: '["https://opensource.org/licenses/MIT"]'
repo_url: "https://example.com/source"
repo_label: "Source"
package_url: "https://example.com/packages/yourlib/"
package_label: "Package index"
footer_status: "Open source · MIT"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "Example Co"
licence_note: "Sample content under the MIT licence."
bookmark_key: "statement:bookmarks"
---
## Three packages, one version

Your library is the core of a small suite of packages that release
together. Every member ships the core's version number, so `yourlib-mcp
X.Y.Z` is meant for `yourlib X.Y.Z`. The wrappers call the shared
`yourlib.services` facade, so every interface behaves the same.

| Package | What it is | Use it when |
| :--- | :--- | :--- |
| [yourlib](https://example.com/packages/yourlib/) | Core library, CLI and REST API | You process bank statements in Python or from a shell |
| [yourlib-mcp](https://example.com/source-mcp) | Model Context Protocol server exposing the library as agent tools | An AI agent reads statements and drafts reversals |
| [yourlib-lsp](https://example.com/source-lsp) | Language Server Protocol server for reversing-entry data files | You author reversal data in an editor with diagnostics |

## Outbound payments

Your library reads what the bank sends back. For the payment files you
send (ISO 20022 pain.001), pair it with a payment-file generator.
