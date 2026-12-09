---
name: "Your Pipeline"
author: "Your Name"
author_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Released under the MIT licence."
tagline: "A fast, memory-safe content pipeline that turns Markdown and templates into minified HTML."
license_url: "https://opensource.org/licenses/MIT"
logo: "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%277%27 fill=%27%235a347d%27/%3E%3Cpath d=%27M8 10h16M8 16h11M8 22h6%27 stroke=%27%23fff%27 stroke-width=%273%27 stroke-linecap=%27round%27/%3E%3C/svg%3E"
banner: "https://example.com/images/screenshot.png"
img_origin: ""
form_origin: "https://example.com"
og_locale: "en_GB"
language: "en-GB"
date: "2026-12-08"
schema: "page"
layout: "faqs"
title: "Frequently asked questions | Your Pipeline"
description: "Answers about usage, concurrency and licensing."
eyebrow: "Questions"
headline: "Frequently asked questions"
lead: "Short answers about using the pipeline."
permalink: "https://example.com/faqs/"
---

<div class="faq-container">
<div class="faq-search-box">
<span class="faq-search-icon" aria-hidden="true"></span>
<input type="search" class="faq-search-input" id="faqSearchInput" placeholder="Filter by keyword" aria-label="Filter the questions" />
</div>

<div class="faq-filter-pills" role="group" aria-label="Question categories">
<button class="faq-pill active" data-filter="all" type="button" aria-pressed="true">All <span class="pill-count">4</span></button>
<button class="faq-pill" data-filter="usage" type="button" aria-pressed="false">Usage <span class="pill-count">2</span></button>
<button class="faq-pill" data-filter="licence" type="button" aria-pressed="false">Licence <span class="pill-count">2</span></button>
</div>

<div class="faq-action-bar">
<span class="faq-count-label" id="faqCountLabel" aria-live="polite">Showing 4 of 4 questions</span>
<button type="button" class="faq-toggle-all-btn" id="faqToggleAllBtn" aria-expanded="false">
<span class="btn-text">Expand all</span>
<span class="chevron" aria-hidden="true"></span>
</button>
</div>

<div class="faq-list" id="faqList">
<details class="faq-card" data-category="usage">
<summary class="faq-summary"><span class="faq-question-wrap"><span class="faq-category-badge">Usage</span><span class="faq-question">Is it a library or a command?</span></span><span class="faq-icon" aria-hidden="true"></span></summary>
<div class="faq-answer"><p>Both. Call it from your code, or run it from a terminal or CI job.</p></div>
</details>
<details class="faq-card" data-category="usage">
<summary class="faq-summary"><span class="faq-question-wrap"><span class="faq-category-badge">Usage</span><span class="faq-question">Can it render pages concurrently?</span></span><span class="faq-icon" aria-hidden="true"></span></summary>
<div class="faq-answer"><p>Yes. Stages are safe to share between threads and templates compile once.</p></div>
</details>
<details class="faq-card" data-category="licence">
<summary class="faq-summary"><span class="faq-question-wrap"><span class="faq-category-badge">Licence</span><span class="faq-question">Which licence applies?</span></span><span class="faq-icon" aria-hidden="true"></span></summary>
<div class="faq-answer"><p>The MIT licence.</p></div>
</details>
<details class="faq-card" data-category="licence">
<summary class="faq-summary"><span class="faq-question-wrap"><span class="faq-category-badge">Licence</span><span class="faq-question">Can I use it commercially?</span></span><span class="faq-icon" aria-hidden="true"></span></summary>
<div class="faq-answer"><p>Yes, in open-source and commercial work alike.</p></div>
</details>
</div>

<div class="faq-no-results" id="faqNoResults">
<p>No questions match your filter.</p>
<button type="button" class="faq-reset-btn" id="faqResetBtn">Clear the filter</button>
</div>
</div>
