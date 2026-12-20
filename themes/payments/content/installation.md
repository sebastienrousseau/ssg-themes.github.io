---
title: "Install Payments: Python, CLI and containers"
description: "Sample installation guide: install the package, run it in a container, and verify an offline install."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "installation"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/installation/"
permalink: "https://example.com/installation/"
id: "https://example.com/installation/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "Install Payments: Python, CLI and containers"
twitter_description: "Sample installation guide: install the package, run it in a container, and verify an offline install."
twitter_url: "https://example.com/installation/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Install Payments: Python, CLI and containers"
item_description: "Sample installation guide: install the package, run it in a container, and verify an offline install."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Installation"
subtitle: "Three ways to install the toolkit, and how to check the result."
excerpt: "Sample installation guide: install the package, run it in a container, and verify an offline install."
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
crumb: "Installation"
parent_url: "/developers/"
parent_label: "Developers"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## Requirements

A supported Python runtime and about 50 MB of disk. No network access is needed at run time.

## Install the package

```sh
python -m pip install payments
payments --version
```

## Run it in a container

```sh
docker run --rm -v "$PWD:/data" example/payments validate -d /data/payments.csv
```

## Offline installs

Download the release archive and its checksums on a connected machine, verify them with `shasum -a 256 -c SHA256SUMS`, and copy both into the isolated network.

## Supported inputs

CSV, Excel, SQLite, JSON, Parquet and MT101 files are read directly. The [example corpus](/example-corpus/) has one sample of each.
