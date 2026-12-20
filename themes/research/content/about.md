---
name: "Research"
short_name: "AT"
title: "Editorial standards and structure | Research"
description: "The corrections policy and sourcing rules Research ships as a template, and how its layouts and colour tokens are put together."
keywords: "research about, editorial standards, corrections policy"
author: "SSG Theme Suite"
date: "2026-08-11"
news_publication_date: "2026-08-11"
layout: "about"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
base_path: "/research/"
en_current: ' aria-current="true"'
fr_current: ''
schema: "page"
tags: ["editorial"]
changefreq: "monthly"
copyright_year: "2026"
label_made_with: "Made with Static Site Generator"
form_origin: "https://example.com"
nav_about: "true"
eyebrow: "About"
headline: "Standards and structure"
lead: "What this theme assumes about how you publish, and how it is put together."
translation_key: "about"
slug_articles: "articles/"
slug_papers: "papers/"
slug_about: "about/"
slug_contact: "contact/"
label_skip: "Skip to main content"
label_home: "Home"
label_langs: "Language"
label_articles: "Articles"
label_papers: "Papers"
label_about: "About"
label_contact: "Contact"
footer_writing: "Writing"
footer_hub: "Hub"
footer_feeds: "Feeds"
footer_built: "Built with"
footer_sitemap: "Sitemap"
footer_licence: "Released under the MIT licence."
footer_colophon: "Built with Static Site Generator (SSG). WCAG 2.2 AA verified in CI."
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
---

## Editorial standards, as a template

Replace this section with your own. It exists because a knowledge hub that
does not state its standards is asking readers to trust it on nothing.

- **Sourcing.** Claims of fact carry a link to a primary source.
- **Corrections.** Material errors get a dated note at the head of the page.
- **Updates.** Non-material changes are silent; anything that changes a
  conclusion gets a note.
- **Disclosure.** Commercial relationships relevant to a piece appear in it.

## How the theme is built

`base.html` holds the document shell and declares a `main` block. Every
page layout opens with `{{#extends "base"}}` and fills that block; the
header and footer are partials. Page copy is Markdown injected with
`{{!content}}`.

Earlier releases of this theme inlined a 183 KB stylesheet into each of
eight layouts: 1.9 MB of duplicated CSS in total that had already drifted into five
different versions. There is now one stylesheet.

## Verifying a change

`make check` parses the token blocks in `_layouts/styles.css` and asserts
every declared pair against its WCAG target in both light and dark: 7:1 for
text, 3:1 for borders and the focus ring. A failing token fails the build.

<section class="faq" aria-labelledby="faq-heading">
  <h2 id="faq-heading" class="faq-title">Questions? Answers.</h2>
  <div class="faq-list">
    <details class="faq-item"><summary>Are these editorial standards binding?</summary><div class="faq-answer"><p>No. They are a template. Replace them with the standards your own publication follows.</p></div></details>
    <details class="faq-item"><summary>How is a correction shown?</summary><div class="faq-answer"><p>A material error gets a dated note at the head of the page. A change that does not affect a conclusion is made silently.</p></div></details>
    <details class="faq-item"><summary>How many stylesheets does the theme load?</summary><div class="faq-answer"><p>One. Every layout shares the same stylesheet, so there is no copy to drift out of step.</p></div></details>
    <details class="faq-item"><summary>How is colour contrast checked?</summary><div class="faq-answer"><p>On every build, in light and dark modes: 7:1 for text, and 3:1 for borders and the focus ring. A failing colour fails the build.</p></div></details>
    <details class="faq-item"><summary>Where do the header and footer come from?</summary><div class="faq-answer"><p>From partials. Each layout extends the base document shell and fills its main block.</p></div></details>
  </div>
</section>
