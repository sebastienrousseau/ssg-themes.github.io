---
title: "Features: parse, filter, reverse, validate | camt053"
description: "What camt053 does with ISO 20022 statements: parsing, filtering, reversing entries, XSD validation, CBPR+ readiness, identifiers and exports."
keywords: "camt053 features, camt.053 parser, return reason codes, reversing entry, ISO 20022 XSD validation, CBPR+"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/camt053/features/"
permalink: "https://example.com/camt053/features/"
name: "camt053"
short_name: "camt053"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Features"
headline: "Features: parse, filter, reverse, validate"
subtitle: "Everything the library, CLI and REST API do today."
last_reviewed: "2026-12-08"
banner_alt: "camt053 logo"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
## Parse

camt053 reads camt.052, camt.053 and camt.054 into a typed,
JSON-serialisable model. Parsing is namespace-agnostic, so every ISO
version from `.001.01` to `.001.14` is read. Missing optional elements read
as `None` or empty, unknown elements are ignored, and XML that is not
well-formed raises `StatementParseError` with the source line.

## Filter and export

Booked entries can be selected by ISO return reason code (AC04, AC06,
MD07 and others), status, booking-date range and amount range, all
combined, through `services.filter_entries(...)` or the `camt053 entries`
flags. The selection exports to CSV or JSON.

## Return reason codes and policy

A slice of the ISO 20022 `ExternalReturnReason1Code` set (the common SEPA
and CBPR+ return reasons) is listed by `camt053 reasons`.
`services.classify_reason(code)` maps a reason to a handling action:
`return`, `retry` or `ignore`, with overrides and a custom default.

## Reverse

`services.generate_reversal` writes a `camt.053.001.14` reversing entry from
the matching entries: the credit/debit indicator flipped, `RvslInd` set and
the return reason carried in `RtrInf`. Generated reversals are checked
against the official ISO 20022 `camt.053.001.14` XSD bundled with the
package; a reversal that does not validate is never returned.

## Validate

`services.validate_statement(xml)` and `camt053 validate` check an inbound
camt.052, camt.053 or camt.054 document against the matching official
ISO 20022 XSD, detected from its namespace.

## CBPR+ readiness and SWIFT charset

`check_cbpr_readiness` runs a CBPR+ November 2026 pre-flight. Opt-in
cleansing transliterates or strips characters outside the SWIFT X set in
the name and narrative fields bound for SWIFT FIN and CBPR+ rails, enforces
field lengths and reports what changed.

## Identifiers and currencies

IBAN, BIC and LEI validators (ISO 13616, 9362 and 17442), and ISO 4217
currencies with their minor units.

## Interfaces

A Python API, a Click CLI and a FastAPI REST API, with MCP and LSP servers
through the [suite](/ecosystem/). Every exception carries a stable,
machine-readable `code`. Structured logging and optional OpenTelemetry
spans and metrics are built in.

## Where it stops

camt053 does not generate payment files (use
[pain001](https://pain001.com/)), parse pacs.\* messages, move files over
bank transports such as EBICS or SWIFTNet, or authenticate REST API
callers: put an authenticating gateway in front of it.
