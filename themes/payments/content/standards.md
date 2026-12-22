---
title: "ISO 20022 standards, explained | Payments"
description: "The ISO 20022 message families, the data-quality checks that decide straight-through processing, and references for pain.001 and every edition."
layout: "hub"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "standards"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/standards/"
permalink: "https://example.com/standards/"
id: "https://example.com/standards/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "ISO 20022 standards, explained | Payments"
twitter_description: "The ISO 20022 message families, the data-quality checks that decide straight-through processing, and references for pain.001 and every edition."
twitter_url: "https://example.com/standards/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "ISO 20022 standards, explained | Payments"
item_description: "The ISO 20022 message families, the data-quality checks that decide straight-through processing, and references for pain.001 and every edition."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Standards"
subtitle: "Every message on the network is ISO 20022. Here is what each family does, and what makes a payment flow straight through."
excerpt: "The ISO 20022 message families, the data-quality checks that decide straight-through processing, and references for pain.001 and every edition."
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
headline: "ISO 20022, end to end."
crumb: "Standards"
hero_cta_url: "/pain-001/"
hero_cta_label: "Start with pain.001"
hero_cta2_url: "/iso20022-roadmap/"
hero_cta2_label: "Migration roadmap"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

<section class="section" aria-labelledby="std-what">
<div class="container split">
<div class="stack-l">
<p class="eyebrow">ISO 20022</p>
<h2 id="std-what">One language for money.</h2>
<p>ISO 20022 is the international standard for financial messages. It replaces the short, fixed fields of the older MT messages with structured data: who pays, who is paid, where they are, and why.</p>
<p>That structure is what lets a payment be screened, routed and reconciled without a person reading it. It only helps if the data is filled in properly, which is why data quality is now the work that matters.</p>
</div>
<div class="table-responsive">
<table class="data-table">
<caption>The message families, and a message from each</caption>
<thead><tr><th scope="col">Family</th><th scope="col">Purpose</th><th scope="col">Example</th></tr></thead>
<tbody>
<tr><th scope="row"><code>pain</code></th><td>Payment initiation, customer to bank</td><td><code>pain.001</code>, <code>pain.008</code></td></tr>
<tr><th scope="row"><code>pacs</code></th><td>Clearing and settlement, bank to bank</td><td><code>pacs.008</code>, <code>pacs.002</code></td></tr>
<tr><th scope="row"><code>camt</code></th><td>Cash management, bank to customer</td><td><code>camt.053</code>, <code>camt.054</code></td></tr>
</tbody>
</table>
</div>
</div>
</section>
<section class="section section-soft" aria-labelledby="std-check">
<div class="container">
<div class="section-head">
<p class="eyebrow">Data quality</p>
<h2 id="std-check">Three checks before the next date.</h2>
<p>The same three faults cause most rejections in a structured world. Each one is a rule the toolkit checks.</p>
</div>
<ul class="bento">
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20.5C12 20.5 18.5 14.6 18.5 9.5A6.5 6.5 0 0 0 5.5 9.5C5.5 14.6 12 20.5 12 20.5Z"/><path d="M9.75 9.5A2.25 2.25 0 1 0 14.25 9.5A2.25 2.25 0 1 0 9.75 9.5Z"/></svg></span><h3>Structured addresses</h3><p>Town and country in their own fields, not one free-text line.</p></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 8.5C8.5 10.43 10.07 12 12 12C13.93 12 15.5 10.43 15.5 8.5C15.5 6.57 13.93 5 12 5C10.07 5 8.5 6.57 8.5 8.5Z"/><path d="M5.5 19.5C5.5 15.6 8.4 13 12 13C15.6 13 18.5 15.6 18.5 19.5Z"/></svg></span><h3>Party identifiers</h3><p>A legal entity identifier or BIC where the scheme asks for one.</p></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6.25 12.5L7.75 12.5C8.16 12.5 8.5 12.86 8.5 13.3L8.5 17.7C8.5 18.14 8.16 18.5 7.75 18.5L6.25 18.5C5.84 18.5 5.5 18.14 5.5 17.7L5.5 13.3C5.5 12.86 5.84 12.5 6.25 12.5Z"/><path d="M11.25 8.5L12.75 8.5C13.16 8.5 13.5 8.86 13.5 9.3L13.5 17.7C13.5 18.14 13.16 18.5 12.75 18.5L11.25 18.5C10.84 18.5 10.5 18.14 10.5 17.7L10.5 9.3C10.5 8.86 10.84 8.5 11.25 8.5Z"/><path d="M16.25 5.5L17.75 5.5C18.16 5.5 18.5 5.81 18.5 6.19L18.5 17.7C18.5 18.14 18.16 18.5 17.75 18.5L16.25 18.5C15.84 18.5 15.5 18.14 15.5 17.7L15.5 6.19C15.5 5.81 15.84 5.5 16.25 5.5Z"/><path d="M4 20.5L20 20.5"/></svg></span><h3>Totals that add up</h3><p>The number of transactions and the control sum match the lines.</p></li>
</ul>
</div>
</section>
<section class="section" aria-labelledby="std-ref">
<div class="container">
<div class="section-head">
<p class="eyebrow">Reference</p>
<h2 id="std-ref">Read the standard, message by message.</h2>
</div>
<ul class="cards">
<li class="card"><h3><a href="/pain-001/">What is pain.001?</a></h3><p>The message a business sends to start a payment, level by level, with an example.</p></li>
<li class="card"><h3><a href="/message-specs/">Message specifications</a></h3><p>The editions supported, field by field.</p></li>
<li class="card"><h3><a href="/iso20022-roadmap/">Migration roadmap</a></h3><p>Each milestone with its date and its source.</p></li>
<li class="card"><h3><a href="/example-corpus/">Example corpus</a></h3><p>Scenarios and the XML each one should produce.</p></li>
<li class="card"><h3><a href="/docs/bank-profiles/">Bank profiles</a></h3><p>Turn a bank's usage guideline into rules you can run.</p></li>
<li class="card"><h3><a href="/2026-iso20022-migration-trends/">2026 briefing</a></h3><p>What changed this year, and what to check next.</p></li>
</ul>
</div>
</section>
<section class="section band" aria-labelledby="std-close">
<div class="container closing">
<h2 id="std-close">Check a file against the standard.</h2>
<p>The browser sandbox reads a sample on your own device and shows each finding with its rule.</p>
<div class="cta-row cta-row-centred"><a class="btn btn-primary" href="/try/">Open the sandbox</a><a class="btn btn-secondary" href="/installation/">Install the toolkit</a></div>
</div>
</section>
