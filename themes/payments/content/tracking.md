---
title: "Payment tracking with the UETR | Payments"
description: "How Payments tracks a payment end to end: one UETR, ISO 20022 status codes in plain words, signed webhooks and statements that reconcile."
layout: "hub"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "tracking"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/tracking/"
permalink: "https://example.com/tracking/"
id: "https://example.com/tracking/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "Payment tracking with the UETR | Payments"
twitter_description: "How Payments tracks a payment end to end: one UETR, ISO 20022 status codes in plain words, signed webhooks and statements that reconcile."
twitter_url: "https://example.com/tracking/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Payment tracking with the UETR | Payments"
item_description: "How Payments tracks a payment end to end: one UETR, ISO 20022 status codes in plain words, signed webhooks and statements that reconcile."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Payment tracking"
subtitle: "One reference follows a payment through every bank it touches, so sender and receiver see the same history."
excerpt: "How Payments tracks a payment end to end: one UETR, ISO 20022 status codes in plain words, signed webhooks and statements that reconcile."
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
headline: "Know where every payment is."
crumb: "Payment tracking"
parent_url: "/solutions/"
parent_label: "Solutions"
hero_cta_url: "/developers/"
hero_cta_label: "Track by API"
hero_cta2_url: "/contact/#treasury"
hero_cta2_label: "Talk to treasury"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

<section class="section" aria-labelledby="trk-ui">
<div class="container split split-flip">
<div class="stack-l">
<p class="eyebrow">One reference</p>
<h2 id="trk-ui">The UETR follows the money.</h2>
<p>Every payment gets a unique end-to-end transaction reference, a UUID, when it is created. Each bank on the route reports against it, so the sender, the receiver and both banks see the same history.</p>
<p>Statuses arrive as <code>pacs.002</code> reports and, for the beneficiary, as a <code>camt.054</code> credit notification. The tracker turns them into the timeline on the right.</p>
<a class="text-link" href="/standards/">The messages behind it <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a>
</div>
<figure class="tracker" aria-labelledby="trk-cap">
<div class="tracker-head"><p class="tracker-title" id="trk-cap"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20.5C12 20.5 18.5 14.6 18.5 9.5A6.5 6.5 0 0 0 5.5 9.5C5.5 14.6 12 20.5 12 20.5Z"/><path d="M9.75 9.5A2.25 2.25 0 1 0 14.25 9.5A2.25 2.25 0 1 0 9.75 9.5Z"/></svg> UETR 3d1f7a52-…-9c04</p><span class="badge badge-warn">Sample: in progress</span></div>
<div class="tracker-amount"><strong>USD 18,400.00</strong><p class="fine"><span>Example Foods SA, Lyon</span> <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg> <span>Example Growers, Mombasa</span></p></div>
<ol class="tracker-steps">
<li class="tracker-step"><span class="tracker-dot"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12A8.5 8.5 0 1 0 20.5 12A8.5 8.5 0 1 0 3.5 12Z"/><path d="M8.2 12.3L10.8 14.8L15.8 9.5"/></svg></span><span class="tracker-step-body"><strong>Accepted by the ordering bank</strong><span>ACSP: settlement in process</span></span><time datetime="2026-12-14T10:02:11Z">10:02</time></li>
<li class="tracker-step"><span class="tracker-dot"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12A8.5 8.5 0 1 0 20.5 12A8.5 8.5 0 1 0 3.5 12Z"/><path d="M8.2 12.3L10.8 14.8L15.8 9.5"/></svg></span><span class="tracker-step-body"><strong>Passed to the intermediary</strong><span>Fee of USD 15.00 deducted, recorded</span></span><time datetime="2026-12-14T10:05:40Z">10:05</time></li>
<li class="tracker-step"><span class="tracker-dot"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12C4.5 16.42 8.08 20 12.5 20C16.92 20 20.5 16.42 20.5 12C20.5 7.58 16.92 4 12.5 4C8.08 4 4.5 7.58 4.5 12Z"/><path d="M12.5 7.5L12.5 12L15.5 14"/></svg></span><span class="tracker-step-body"><strong>Awaiting the beneficiary bank</strong><span>PDNG: local cut-off is 14:00 EAT</span></span><time datetime="2026-12-14T10:06:02Z">10:06</time></li>
</ol>
<figcaption class="tracker-foot"><span>Expected credit <strong>today</strong></span><span class="badge">Pending</span></figcaption>
</figure>
</div>
</section>
<section class="section section-soft" aria-labelledby="codes-heading">
<div class="container">
<div class="section-head">
<p class="eyebrow">Statuses</p>
<h2 id="codes-heading">Six codes say where a payment is.</h2>
<p>The tracker shows ISO 20022 status codes in words, and keeps the code beside them for your systems.</p>
</div>
<div class="table-responsive">
<table class="data-table">
<caption>ISO 20022 transaction status codes, as the tracker shows them</caption>
<thead><tr><th scope="col">Code</th><th scope="col">Shown as</th><th scope="col">What it means for you</th></tr></thead>
<tbody>
<tr><th scope="row"><code>ACTC</code></th><td>Checked</td><td>The instruction passed technical and syntax checks.</td></tr>
<tr><th scope="row"><code>ACSP</code></th><td>In process</td><td>Accepted; settlement is under way.</td></tr>
<tr><th scope="row"><code>PDNG</code></th><td>Pending</td><td>Waiting on a bank, a cut-off or a check. The reason is shown.</td></tr>
<tr><th scope="row"><code>ACSC</code></th><td>Settled</td><td>The ordering side has settled.</td></tr>
<tr><th scope="row"><code>ACCC</code></th><td>Credited</td><td>The money is in the beneficiary's account.</td></tr>
<tr><th scope="row"><code>RJCT</code></th><td>Rejected</td><td>Stopped, with the reason code and the rule it broke.</td></tr>
</tbody>
</table>
</div>
</div>
</section>
<section class="section" aria-labelledby="trk-how">
<div class="container">
<div class="section-head">
<p class="eyebrow">How to use it</p>
<h2 id="trk-how">Three ways to see a status.</h2>
</div>
<ol class="steps">
<li><h3>In the portal</h3><p>Search by UETR, amount or end-to-end ID and see the timeline above.</p></li>
<li><h3>By webhook</h3><p>Receive each status as a signed event the moment a bank reports it.</p></li>
<li><h3>In your statements</h3><p>The UETR is carried into <code>camt.053</code>, so reconciliation matches on it.</p></li>
</ol>
</div>
</section>
<section class="section band" aria-labelledby="trk-dev">
<div class="container split split-flip split-centre">
<div class="stack-l">
<p class="eyebrow">For developers</p>
<h2 id="trk-dev">Subscribe once, hear every hop.</h2>
<p>Each event carries the UETR, the status code, the reporting bank and any fee taken, signed so you can verify it came from the network.</p>
<a class="btn btn-primary" href="/developers/">Developer hub</a>
</div>
<figure class="code-window">
<div class="code-bar"><figcaption class="fine">Sample webhook event</figcaption></div>
<pre tabindex="0"><code>{
  <span class="tok-p">"type"</span>: <span class="tok-s">"payment.status"</span>,
  <span class="tok-p">"uetr"</span>: <span class="tok-s">"eb6305c9-1f7f-49de-aed0-16487c27b42d"</span>,
  <span class="tok-p">"status"</span>: <span class="tok-s">"ACCC"</span>,
  <span class="tok-p">"reported_by"</span>: <span class="tok-s">"EXMPGB2LXXX"</span>,
  <span class="tok-p">"charges"</span>: [],
  <span class="tok-p">"at"</span>: <span class="tok-s">"2026-12-14T09:18:14Z"</span>
}</code></pre>
</figure>
</div>
</section>
<section class="faq section" aria-labelledby="trk-faq">
<div class="container">
<div class="section-head"><p class="eyebrow">Questions</p><h2 id="trk-faq" class="faq-title">Tracking, answered.</h2></div>
<div class="faq-list">
<details class="faq-item"><summary>Do both banks need to be on the network?</summary><div class="faq-answer"><p>No. A payment is tracked as far as the last bank that reports. The timeline says plainly where reporting stops.</p></div></details>
<details class="faq-item"><summary>Can the beneficiary see the status?</summary><div class="faq-answer"><p>Yes, with the UETR. The sender can share it, and the receiving bank sees it in the credit notification.</p></div></details>
<details class="faq-item"><summary>Is the tracking data kept?</summary><div class="faq-answer"><p>Status history is kept for the period your agreement sets, then deleted. The privacy notice says what a live site keeps and for how long.</p></div></details>
</div>
</div>
</section>
