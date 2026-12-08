---
title: "camt053: ISO 20022 camt.053 statements in Python"
description: "Parse ISO 20022 camt.053, camt.052 and camt.054 bank statements, find entries by return reason code, and generate validated reversing entries."
keywords: "camt053, camt.053, ISO 20022, bank statement parser, reversing entry, AC04, camt.052, camt.054, Python"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "index"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/camt053/"
permalink: "https://example.com/camt053/"
name: "camt053"
short_name: "camt053"
schema: "page"
changefreq: "weekly"
news_publication_date: "2026-12-08"
eyebrow: "ISO 20022 bank statements"
headline: "camt053: ISO 20022 camt.053 statements in Python"
subtitle: "Read camt.053 statements and reverse returned entries."
last_reviewed: "2026-12-08"
banner_alt: "camt053 logo"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
camt053 is an open-source Python library, CLI and REST API for ISO 20022
Bank-to-Customer cash management messages. It reads the statements a bank
sends (camt.053), the intraday reports (camt.052) and the debit and credit
notifications (camt.054), and it turns a returned payment into the
reversing entry your books need.

It is the core of a suite of six packages that release together at one
version, dual-licensed Apache-2.0 or MIT. For outbound payment files, use
its sibling [pain001](https://pain001.com/).
