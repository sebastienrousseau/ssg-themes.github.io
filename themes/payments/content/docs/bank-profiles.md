---
title: "Build a private bank profile for validation"
description: "Sample guide: turn a bank's implementation guide into a private validation profile without it leaving your network."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "docs-bank-profiles"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/docs/bank-profiles/"
permalink: "https://example.com/docs/bank-profiles/"
id: "https://example.com/docs/bank-profiles/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "Build a private bank profile for validation"
twitter_description: "Sample guide: turn a bank's implementation guide into a private validation profile without it leaving your network."
twitter_url: "https://example.com/docs/bank-profiles/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Build a private bank profile for validation"
item_description: "Sample guide: turn a bank's implementation guide into a private validation profile without it leaving your network."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Guide"
subtitle: "Turn your bank's usage guideline into a validated profile, in-house."
excerpt: "Sample guide: turn a bank's implementation guide into a private validation profile without it leaving your network."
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
crumb: "Bank profiles"
parent_url: "/standards/"
parent_label: "Standards"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## Why a profile

Each bank publishes an implementation guide that narrows the ISO 20022 schema: required fields, allowed codes and length limits. A profile encodes those rules so files are checked against them.

## Steps

1. Collect Bank A's implementation guide for the message edition you send.
2. List each rule as a field path, a condition and a message.
3. Save the rules as a profile file in your own repository.
4. Run `payments validate --profile bank-a.toml` on a known-good file, then on a known-bad one.

## Keep it private

A profile describes your bank relationship. Keep it in your own repository and never upload it anywhere.
