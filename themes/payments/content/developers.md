---
title: "Payments for developers: API and toolkit"
description: "Build on the Payments sample network: a REST API with idempotency keys, signed status webhooks and an open-source toolkit that checks files first."
layout: "hub"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "en-GB"
locale: "en_GB"
hreflang: "en"
translation_key: "developers"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, payments infrastructure, payment tracking, sample"
url: "https://example.com/payments/developers/"
permalink: "https://example.com/developers/"
id: "https://example.com/developers/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Abstract blue layers, the sample social card of the Payments theme."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Abstract blue layers, the sample social card of the Payments theme."
twitter_title: "Payments for developers: API and toolkit"
twitter_description: "Build on the Payments sample network: a REST API with idempotency keys, signed status webhooks and an open-source toolkit that checks files first."
twitter_url: "https://example.com/developers/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Payments for developers: API and toolkit"
item_description: "Build on the Payments sample network: a REST API with idempotency keys, signed status webhooks and an open-source toolkit that checks files first."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Developers"
subtitle: "Send a payment in one call, follow it by webhook, and check every file before it leaves your systems."
excerpt: "Build on the Payments sample network: a REST API with idempotency keys, signed status webhooks and an open-source toolkit that checks files first."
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
headline: "Build on the network."
crumb: "Developers"
hero_cta_url: "/documentation/"
hero_cta_label: "Read the reference"
hero_cta2_url: "/try/"
hero_cta2_label: "Open the sandbox"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

<section class="section" aria-labelledby="dev-start">
<div class="container">
<div class="section-head">
<p class="eyebrow">Quick start</p>
<h2 id="dev-start">From key to tracked payment in four steps.</h2>
</div>
<ol class="steps">
<li><h3>Get a sandbox key</h3><p>Issued the same day, scoped to test banks on both sides.</p></li>
<li><h3>Check your data</h3><p>Run the open-source toolkit on a sample file to see what a bank would reject.</p></li>
<li><h3>Send a payment</h3><p>One <code>POST /v1/payments</code> with an idempotency key.</p></li>
<li><h3>Listen for statuses</h3><p>Subscribe to signed webhooks and follow the UETR.</p></li>
</ol>
</div>
</section>
<section class="section band" aria-labelledby="dev-code">
<div class="container split split-flip split-centre">
<div class="stack-l">
<p class="eyebrow">Toolkit</p>
<h2 id="dev-code">Check before you send.</h2>
<p>The validation library is open source. It reads CSV, Excel, JSON, Parquet and MT101, writes <code>pain.001</code>, and checks it against the official XSD and the scheme rulebook you choose.</p>
<div class="cta-row"><a class="btn btn-primary" href="/installation/">Install the toolkit</a><a class="btn btn-secondary" href="/try/">Try it in the browser</a></div>
</div>
<figure class="code-window" data-copy-group>
<div class="code-bar"><figcaption class="fine">Python</figcaption><button class="btn btn-secondary code-copy" type="button" data-copy="dev-snippet" data-label-copied="Copied">Copy</button></div>
<pre tabindex="0"><code id="dev-snippet"><span class="tok-k">from</span> payments <span class="tok-k">import</span> validate_scheme
<span class="tok-c"># rows: your payment records</span>
result = validate_scheme(rows, profile=<span class="tok-s">"sepa-sct"</span>)
<span class="tok-k">for</span> finding <span class="tok-k">in</span> result.violations:
    print(finding.index, finding.rule, finding.message)</code></pre>
<p class="visually-hidden" aria-live="polite" data-copy-status></p>
</figure>
</div>
</section>
<section class="section" aria-labelledby="dev-tools">
<div class="container">
<div class="section-head">
<p class="eyebrow">Tools</p>
<h2 id="dev-tools">Where you already work.</h2>
</div>
<ul class="bento">
<li class="tile tile-wide"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 6L3.8 12L9.5 18"/><path d="M14.5 6L20.2 12L14.5 18"/></svg></span><h3>API and CLI reference</h3><p>Every endpoint, command, option and exit code, and the shape of a finding.</p><a class="text-link" href="/documentation/">Open the reference <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 8.5L10.5 12.5L5.5 16.5"/><path d="M12.5 16.5L18.5 16.5"/></svg></span><h3>Command line</h3><p>Validate in CI: a non-zero exit fails the job.</p><a class="text-link" href="/installation/">Installation <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 11L9 14.25L5.5 17.5"/><path d="M11.5 17.5L15.5 17.5"/><g fill="currentColor" stroke="none"><path d="M17.6 9C17.6 9.5 18 9.9 18.5 9.9C19 9.9 19.4 9.5 19.4 9C19.4 8.5 19 8.1 18.5 8.1C18 8.1 17.6 8.5 17.6 9Z"/></g></svg></span><h3>payments-mcp</h3><p>Read-only payment tools for AI agents, with a person approving every change.</p><a class="text-link" href="/mcp-server/">MCP server <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 10.5A5.5 5.5 0 1 0 16 10.5A5.5 5.5 0 1 0 5 10.5Z"/><path d="M14.6 14.6L19 19"/></svg></span><h3>payments-lsp</h3><p>Findings in your editor while you type.</p><a class="text-link" href="/lsp-server/">Language server <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12.5 3.5L12.5 14.5"/><path d="M8.77 11L12.5 14.5L15.77 11"/><path d="M4.5 13.5L4.5 18.5C4.5 19.6 5.46 20.5 6.63 20.5L17.63 20.5C18.66 20.5 19.5 19.6 19.5 18.5L19.5 13.5"/></svg></span><h3>Example corpus</h3><p>Inputs with their expected XML, for your own tests.</p><a class="text-link" href="/example-corpus/">Example corpus <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
</ul>
</div>
</section>
<section class="section section-soft" aria-labelledby="dev-req">
<div class="container split">
<div class="stack">
<p class="eyebrow">Requirements</p>
<h2 id="dev-req">What you need.</h2>
<p>The toolkit needs a supported Python runtime and about 50 MB of disk, and runs offline once installed. The API needs HTTPS and a key; the sandbox needs nothing else.</p>
</div>
<dl class="stats">
<div class="stat"><dt>Licence of the toolkit</dt><dd>MIT</dd></div>
<div class="stat"><dt>Network access at run time</dt><dd>None</dd></div>
</dl>
</div>
</section>
