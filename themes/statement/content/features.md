---
title: "Features: parse, filter, reverse, validate | Your library"
description: "What Your library does with ISO 20022 statements: parsing, filtering, reversing entries, XSD validation, identifiers and exports."
keywords: "features, camt.053 parser, return reason codes, reversing entry, ISO 20022 XSD validation"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/statement/features/"
permalink: "https://example.com/features/"
name: "Your library"
short_name: "Your library"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Features"
headline: "Features: parse, filter, reverse, validate"
subtitle: "What the sample library, CLI and REST API do."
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
## Parse

Your library reads camt.052, camt.053 and camt.054 into a typed,
JSON-serialisable model. Parsing is namespace-agnostic, so each message
version reads the same way. Missing optional elements read as `None` or
empty, unknown elements are ignored, and XML that is not well-formed
raises `StatementParseError` with the source line.

## Filter and export

Booked entries can be selected by ISO return reason code (AC04, AC06,
MD07 and others), status, booking-date range and amount range, all
combined, through `services.filter_entries(...)` or the `yourlib entries`
flags. The selection exports to CSV or JSON.

## Return reason codes and policy

The common ISO 20022 return reasons are listed by `yourlib reasons`.
`services.classify_reason(code)` maps a reason to a handling action:
`return`, `retry` or `ignore`, with overrides and a custom default.

## Reverse

`services.generate_reversal` writes a camt.053 reversing entry from the
matching entries: the credit/debit indicator flipped, `RvslInd` set and
the return reason carried in `RtrInf`. Generated reversals are checked
against the ISO 20022 XSD bundled with the package; a reversal that does
not validate is never returned.

## Validate

`services.validate_statement(xml)` and `yourlib validate` check an
inbound camt.052, camt.053 or camt.054 document against the matching
ISO 20022 XSD, detected from its namespace.

## Identifiers and currencies

IBAN, BIC and LEI validators (ISO 13616, 9362 and 17442), and ISO 4217
currencies with their minor units.

## Interfaces

A Python API, a CLI and a REST API, with MCP and LSP servers through the
[suite](/ecosystem/). Every exception carries a stable, machine-readable
`code`.

## Where it stops

Your library does not generate payment files, parse pacs.\* messages,
move files over bank transports, or authenticate REST API callers: put an
authenticating gateway in front of it.
