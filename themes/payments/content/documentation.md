---
title: "API and CLI reference: endpoints and codes"
description: "Reference for the Payments sample API and toolkit: payment and event endpoints, commands, exit codes and the shape of a validation finding."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "documentation"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/documentation/"
permalink: "https://example.com/documentation/"
id: "https://example.com/documentation/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "API and CLI reference: endpoints and codes"
twitter_description: "Reference for the Payments sample API and toolkit: payment and event endpoints, commands, exit codes and the shape of a validation finding."
twitter_url: "https://example.com/documentation/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "API and CLI reference: endpoints and codes"
item_description: "Reference for the Payments sample API and toolkit: payment and event endpoints, commands, exit codes and the shape of a validation finding."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Reference"
subtitle: "Endpoints, commands, options, exit codes and the shape of a finding."
excerpt: "Reference for the Payments sample API and toolkit: payment and event endpoints, commands, exit codes and the shape of a validation finding."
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
crumb: "Reference"
parent_url: "/developers/"
parent_label: "Developers"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## Commands

| Command | What it does |
| --- | --- |
| `payments validate` | Checks source data against a scheme rulebook |
| `payments generate` | Writes a pain.001 document and checks it against the XSD |
| `payments serve` | Starts the REST service |

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Every check passed |
| 1 | At least one finding |
| 2 | The input could not be read |

## Findings

Each finding is a record with the row, the column, the rule identifier and a message. Store findings beside the payment file so a reviewer can see what was checked.

## Configuration

Options can be set on the command line or in a `payments.toml` file in the working directory. Command-line options win.
