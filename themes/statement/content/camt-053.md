---
title: "What is camt.053? ISO 20022 statements | Your library"
description: "camt.053 is the ISO 20022 Bank To Customer Statement. The messages Your library reads (camt.052, camt.053, camt.054) and what it does with each."
keywords: "what is camt.053, camt.052, camt.054, ISO 20022 bank to customer statement, BkToCstmrStmt"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/statement/camt-053/"
permalink: "https://example.com/camt-053/"
name: "Your library"
short_name: "Your library"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "ISO 20022"
headline: "What is camt.053? ISO 20022 statements"
subtitle: "The Bank-to-Customer messages, and what Your library does with each."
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
## Bank-to-Customer cash management

ISO 20022 defines three messages a bank sends its customer about an
account. Your library reads all three:

| Message type | Name | Your library |
| :--- | :--- | :--- |
| `camt.052` | Bank To Customer Account Report | read |
| `camt.053` | Bank To Customer Statement | read and reverse |
| `camt.054` | Bank To Customer Debit Credit Notification | read |

The parser is namespace-agnostic, so each published version of these
messages reads the same way, and the schemas it validates against ship
with the package.

## The shape of a statement

A camt.053 document holds a group header (`GrpHdr`) and one or more
statements (`Stmt`). Each statement names the account (`Acct`), carries
its balances (`Bal`) and lists its entries (`Ntry`): an amount, a
credit/debit indicator, a status such as `BOOK`, and transaction details.
A returned payment carries its return reason in `RtrInf`, for example
`AC04` (closed account).

## From return to reversal

When a credit is booked and then returned, the books need the opposite
entry. Your library finds the entries with the return reason you name and
writes the reversing entry as a camt.053 document, with the credit/debit
indicator flipped and `RvslInd` set, then validates it against the schema
before returning it.
