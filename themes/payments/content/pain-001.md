---
title: "What is pain.001? ISO 20022 credit transfer initiation"
description: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "pain-001"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/pain-001/"
permalink: "https://example.com/pain-001/"
id: "https://example.com/pain-001/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "What is pain.001? ISO 20022 credit transfer initiation"
twitter_description: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
twitter_url: "https://example.com/pain-001/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "What is pain.001? ISO 20022 credit transfer initiation"
item_description: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "ISO 20022 explained"
subtitle: "The message a business sends its bank to start one or more credit transfers."
excerpt: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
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
crumb: "pain.001"
parent_url: "/standards/"
parent_label: "Standards"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## The message in one paragraph

`pain.001` (CustomerCreditTransferInitiation) is the message a company sends its bank to ask for one or more payments. It belongs to ISO 20022, the global standard for payment messages. The bank checks the file, then turns each payment into a message between banks, such as `pacs.008`.

## The three levels of a pain.001 file

A pain.001 file has three levels:

1. **Group header** (`GrpHdr`): the file's ID, when it was made, how many payments it holds and their total.
2. **Payment information** (`PmtInf`): who pays, from which account and bank, on what date and by what method.
3. **Credit transfer transaction** (`CdtTrfTxInf`): one per payment, with the amount, who gets paid and a note on what the money is for.

## Which pain.001 version your bank accepts

The message has several published versions. Each bank's guide says which ones it accepts. Newer versions add structured addresses and clearer ways to name each party.

## A minimal example

```xml
<CdtTrfTxInf>
  <PmtId><EndToEndId>INV-1001</EndToEndId></PmtId>
  <Amt><InstdAmt Ccy="EUR">150.00</InstdAmt></Amt>
  <Cdtr><Nm>Example Supplier</Nm></Cdtr>
  <RmtInf><Ustrd>Invoice 1001</Ustrd></RmtInf>
</CdtTrfTxInf>
```
