---
title: "What is pain.001? The ISO 20022 credit transfer initiation message"
description: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
name: "Remit"
short_name: "remit"
keywords: "ISO 20022, pain.001, payment initiation, sample"
url: "https://example.com/remit/pain-001/"
permalink: "https://example.com/pain-001/"
id: "https://example.com/pain-001/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample artwork of the Remit theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample artwork of the Remit theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample artwork of the Remit theme."
twitter_title: "What is pain.001? The ISO 20022 credit transfer initiation message"
twitter_description: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
twitter_url: "https://example.com/pain-001/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#0b0e14"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "What is pain.001? The ISO 20022 credit transfer initiation message"
item_description: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "ISO 20022 explained"
subtitle: "The message a business sends its bank to start one or more credit transfers."
excerpt: "An introduction to the ISO 20022 pain.001 message: what it is for, how it is structured, and how its editions differ."
last_reviewed: "2026-01-15"
news_publication_date: "2026-01-15"
brand_name: "Remit"
brand_url: "https://example.com/"
og_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
og_image_width: "1200"
og_image_height: "742"
storage_prefix: "remit"
form_origin: "https://example.com"
mcp_name: "remit-mcp"
mcp_url: "/mcp-server/"
lsp_name: "remit-lsp"
lsp_url: "/lsp-server/"
mt101_url: "/loader-mt101/"
xlsx_url: "/loader-xlsx/"
footer_note: "Example Co. Sample content under the MIT licence: replace it with your own."
---

## The message in one paragraph

`pain.001` (CustomerCreditTransferInitiation) is the ISO 20022 message a company sends to its bank to request one or more credit transfers. The bank checks it, then turns each instruction into interbank messages such as `pacs.008`.

## Structure

A document has three levels:

1. **Group header** (`GrpHdr`): the message identifier, creation time, number of transactions and control sum.
2. **Payment information** (`PmtInf`): the debtor, the debtor's account and agent, the requested execution date and the payment method.
3. **Credit transfer transaction** (`CdtTrfTxInf`): one per payment, with the amount, the creditor and the remittance information.

## Editions

The message has several published editions. Banks state which ones they accept in their implementation guides, and newer editions add structured addresses and richer party identification.

## A minimal example

```xml
<CdtTrfTxInf>
  <PmtId><EndToEndId>INV-1001</EndToEndId></PmtId>
  <Amt><InstdAmt Ccy="EUR">150.00</InstdAmt></Amt>
  <Cdtr><Nm>Example Supplier</Nm></Cdtr>
  <RmtInf><Ustrd>Invoice 1001</Ustrd></RmtInf>
</CdtTrfTxInf>
```
