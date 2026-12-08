---
title: "The camt053 suite: six packages, one version | camt053"
description: "The camt053 suite: the core library, MCP and LSP servers, MT940 and MT942 loaders and an Excel writer, all released together at one version."
keywords: "camt053-mcp, camt053-lsp, camt053-loader-mt940, camt053-loader-mt942, camt053-writer-xlsx"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/camt053/ecosystem/"
permalink: "https://example.com/camt053/ecosystem/"
name: "camt053"
short_name: "camt053"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "The suite"
headline: "The camt053 suite: six packages, one version"
subtitle: "Every member calls the core's services facade and ships its version."
last_reviewed: "2026-12-08"
banner_alt: "camt053 logo"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
## Six packages, one version

camt053 is the core of six packages that release together. Every member
ships the core's version number, so `camt053-mcp 0.0.27` is meant for
`camt053 0.0.27`. The wrappers, loaders and writer call the shared
`camt053.services` facade, so every interface behaves the same. A daily
check against PyPI fails when a member disagrees.

| Package | What it is | Use it when |
| :--- | :--- | :--- |
| [camt053](https://pypi.org/project/camt053/) | Core library, Click CLI and FastAPI REST API | You process bank statements in Python or from a shell |
| [camt053-mcp](https://github.com/sebastienrousseau/camt053-mcp) | Model Context Protocol server exposing the library as agent tools | An AI agent reads statements and drafts reversals |
| [camt053-lsp](https://github.com/sebastienrousseau/camt053-lsp) | Language Server Protocol server for reversing-entry data files | You author reversal data in an editor with diagnostics |
| [camt053-loader-mt940](https://github.com/sebastienrousseau/camt053-loader-mt940) | SWIFT MT940 statements to a camt.053 `ParsedDocument` | Your bank still sends MT940 |
| [camt053-loader-mt942](https://github.com/sebastienrousseau/camt053-loader-mt942) | SWIFT MT942 interim reports to a camt.052 `ParsedDocument` | You receive intraday MT942 reports |
| [camt053-writer-xlsx](https://github.com/sebastienrousseau/camt053-writer-xlsx) | Excel `.xlsx` writer for parsed statements | Someone downstream wants a spreadsheet |

## Outbound payments

camt053 reads what the bank sends back. For the payment files you send,
the sibling [pain001](https://pain001.com/) suite generates and validates
ISO 20022 pain.001.
