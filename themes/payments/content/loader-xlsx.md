---
title: "Excel loader: convert governed workbooks without rekeying"
description: "Sample product page for a loader that turns payment workbooks into validated records."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "loader-xlsx"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/loader-xlsx/"
permalink: "https://example.com/loader-xlsx/"
id: "https://example.com/loader-xlsx/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "Excel loader: convert governed workbooks without rekeying"
twitter_description: "Sample product page for a loader that turns payment workbooks into validated records."
twitter_url: "https://example.com/loader-xlsx/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Excel loader: convert governed workbooks without rekeying"
item_description: "Sample product page for a loader that turns payment workbooks into validated records."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Treasury teams"
subtitle: "Turn governed payment workbooks into validated records without copy and paste."
excerpt: "Sample product page for a loader that turns payment workbooks into validated records."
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
crumb: "Excel loader"
parent_url: "/solutions/"
parent_label: "Solutions"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## Why a loader

Payment runs often start in a spreadsheet. The loader reads named sheets and columns, so nobody retypes amounts or account numbers.

## Mapping

A small mapping file names the sheet and the column for each field. Unknown columns are reported, not ignored.

## Usage

```sh
payments validate -d payments.xlsx --sheet Payments --scheme sepa-sct
```
