---
title: "What is camt.053? ISO 20022 statements | camt053"
description: "camt.053 is the ISO 20022 Bank To Customer Statement. The messages camt053 reads (camt.052, camt.053, camt.054) and the versions it supports."
keywords: "what is camt.053, camt.052, camt.054, ISO 20022 bank to customer statement, BkToCstmrStmt"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/camt053/camt-053/"
permalink: "https://example.com/camt053/camt-053/"
name: "camt053"
short_name: "camt053"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "ISO 20022"
headline: "What is camt.053? ISO 20022 statements"
subtitle: "The Bank-to-Customer messages, and what camt053 does with each."
last_reviewed: "2026-12-08"
banner_alt: "camt053 logo"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
## Bank-to-Customer cash management

ISO 20022 defines three messages a bank sends its customer about an
account. camt053 reads all three:

| Message type | Name | camt053 |
| :--- | :--- | :--- |
| `camt.052.001.14` | Bank To Customer Account Report | read |
| `camt.053.001.14` | Bank To Customer Statement | read and reverse |
| `camt.054.001.14` | Bank To Customer Debit Credit Notification | read |

The parser reads every ISO version of these messages; the official XSDs
for `.001.01` to `.001.14` ship with the package.

## The shape of a statement

A camt.053 document holds a group header (`GrpHdr`) and one or more
statements (`Stmt`). Each statement names the account (`Acct`), carries
its balances (`Bal`) and lists its entries (`Ntry`): an amount, a
credit/debit indicator, a status such as `BOOK`, and transaction details.
A returned payment carries its return reason in `RtrInf`, for example
`AC04` (closed account).

## From return to reversal

When a credit is booked and then returned, the books need the opposite
entry. camt053 finds the entries with the return reason you name and
writes the reversing entry as a `camt.053.001.14` document, with the
credit/debit indicator flipped and `RvslInd` set, then validates it
against the official schema before returning it.
