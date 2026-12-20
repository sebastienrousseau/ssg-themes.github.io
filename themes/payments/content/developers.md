---
title: "Payments for developers: install, integrate, check in CI"
description: "Sample developer landing page: install the library, call it from code, and check every payment file in continuous integration."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, pain.001, payment initiation, sample"
url: "https://example.com/payments/developers/"
permalink: "https://example.com/developers/"
id: "https://example.com/developers/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample artwork of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample artwork of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample artwork of the Payments theme."
twitter_title: "Payments for developers: install, integrate, check in CI"
twitter_description: "Sample developer landing page: install the library, call it from code, and check every payment file in continuous integration."
twitter_url: "https://example.com/developers/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#0b0e14"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Payments for developers: install, integrate, check in CI"
item_description: "Sample developer landing page: install the library, call it from code, and check every payment file in continuous integration."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Developers"
subtitle: "Install it, call it from your code, and check every payment file before it reaches the bank."
excerpt: "Sample developer landing page: install the library, call it from code, and check every payment file in continuous integration."
last_reviewed: "2026-01-15"
news_publication_date: "2026-01-15"
brand_name: "Payments"
brand_url: "https://example.com/"
og_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
og_image_width: "1200"
og_image_height: "742"
storage_prefix: "payments"
form_origin: "https://example.com"
mcp_name: "payments-mcp"
mcp_url: "/mcp-server/"
lsp_name: "payments-lsp"
lsp_url: "/lsp-server/"
mt101_url: "/loader-mt101/"
xlsx_url: "/loader-xlsx/"
footer_note: "Example Co. Sample content under the MIT licence: replace it with your own."
---

## Install

Install the package with your language's package manager, then run `payments --help` to see the commands. The [installation guide](/installation/) covers containers and offline installs.

## Use it as a library

```python
from payments import validate_scheme

result = validate_scheme(rows, profile="sepa-sct")
for finding in result.violations:
    print(finding.index, finding.rule, finding.message)
```

## Check files in CI

Run `payments validate` on every change to the data that feeds a payment run. A non-zero exit code fails the job, and every finding names the rule it came from.

## Other interfaces

- A REST service for systems that cannot call the library directly.
- [payments-mcp](/mcp-server/) for AI agents, with a human reviewing every change.
- [payments-lsp](/lsp-server/) for live diagnostics in an editor.
