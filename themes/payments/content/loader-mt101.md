---
title: "MT101 loader: move legacy transfer requests to ISO 20022"
description: "Sample product page for a loader that converts MT101 request-for-transfer messages into pain.001."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "loader-mt101"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/loader-mt101/"
permalink: "https://example.com/loader-mt101/"
id: "https://example.com/loader-mt101/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "MT101 loader: move legacy transfer requests to ISO 20022"
twitter_description: "Sample product page for a loader that converts MT101 request-for-transfer messages into pain.001."
twitter_url: "https://example.com/loader-mt101/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "MT101 loader: move legacy transfer requests to ISO 20022"
item_description: "Sample product page for a loader that converts MT101 request-for-transfer messages into pain.001."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Legacy migration"
subtitle: "Convert MT101 request-for-transfer messages to pain.001 with explicit conversion findings."
excerpt: "Sample product page for a loader that converts MT101 request-for-transfer messages into pain.001."
last_reviewed: "2026-01-15"
news_publication_date: "2026-01-15"
brand_name: "Payments"
brand_url: "https://example.com/"
og_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
og_image_width: "1200"
og_image_height: "742"
storage_prefix: "payments"
form_origin: "https://example.com"
footer_note: "Payments is a sample brand. Sample content under the MIT licence: replace it with your own."
crumb: "MT101 migration"
parent_url: "/solutions/"
parent_label: "Solutions"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## Why convert

Many treasury systems still produce MT101 messages. The loader reads them and produces a pain.001 document, reporting every field it had to map or could not carry over.

## How it works

1. Parse the MT101 blocks and fields.
2. Map each field to its ISO 20022 element.
3. Report anything lossy as a finding.
4. Validate the result against the XSD.

## Usage

```sh
payments generate -d transfers.mt101 -t pain.001.001.09 -o out/
```
