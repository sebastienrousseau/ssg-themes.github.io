---
form_origin: "https://example.com"
author: "SSG Theme Suite"
date: "2026-08-30"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
label_made_with: "Made with SSG"
locale_path: "/stablo/"
base_path: "/stablo/"
en_current: ' aria-current="true"'
fr_current: ""
name: "Stablo"
short_name: "ST"
tagline: "Stories about making an independent magazine."
slug_archive: "archive"
slug_about: "about"
nav_home: "Home"
nav_archive: "Archive"
nav_about: "About"
cur_home: ""
cur_archive: ""
cur_about: ""
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Theme"
label_theme_system: "System"
label_light: "Light"
label_dark: "Dark"
label_crumbs: "Breadcrumb"
label_footer_nav: "Footer"
label_sections: "Sections"
nf_eyebrow: "404"
nf_h: "That page is not here"
nf_lead: "The link may be old, or the post may have been renamed. The archive lists everything that exists."
nf_cta: "Back to the blog"
footer_note: "An editorial magazine theme for Static Site Generator, published under MIT. The stories and contributors are fictional samples."
copyright: "© 2026 SSG Theme Suite. Licensed under MIT."
screenshot_alt: "The Stablo home page: a centred wordmark between the page links and the reader controls, and large story cards with section labels, bylines and dates."
translation_key: "post-3"
title: "Publish one issue in two languages | Stablo"
description: "Set up translation, captions and editorial review before publishing a bilingual magazine issue."
keywords: "bilingual magazine, translation, proofreading"
post_title: "Publish one issue in two languages"
post_cat: "Editing"
post_author: "Inès Moreau"
post_date: "3 August 2026"
post_iso: "2026-08-03"
post_read: "2 min read"
layout: "post"
label_theme_light: "Light"
label_theme_dark: "Dark"
nav_topics: "Topics"
slug_topics: "topics"
cur_topics: ""
nav_authors: "Authors"
slug_authors: "authors"
cur_authors: ""
label_subscribe: "Subscribe"
label_follow: "Follow"
label_rss: "RSS feed"
label_atom: "Atom feed"
label_by_email: "Email newsletter"
nl_h: "New stories by email"
nl_lead: "Get each new story in your inbox on the day it is published."
nl_label: "Email address"
nl_button: "Subscribe"
nl_note: "Demo form: it sends nothing until you set your email provider’s address in newsletter_action."
newsletter_action: "https://example.com/subscribe"
label_toc: "On this page"
label_share: "Share this story"
label_email: "Email"
label_copy: "Copy link"
label_copied: "Link copied"
label_new_tab: "(opens in a new tab)"
label_written_by: "Written by"
label_related: "Keep reading"
label_all_stories: "All stories"
post_cat_href: "/stablo/topics/editing/"
topic_url: "topics/editing/"
post_author_href: "/stablo/authors/ines-moreau/"
author_url: "authors/ines-moreau/"
author_initials: "IM"
author_role: "Editor, bilingual issues"
author_bio: "Inès edits the magazine’s bilingual issues, from the shared outline to the last caption check in both languages. She is a fictional contributor, written for this demo."
toc: "<li><a href=\"#agree-the-outline-first\">Agree the outline first</a></li><li><a href=\"#keep-the-handoff-small\">Keep the handoff small</a></li><li><a href=\"#pair-the-pages-on-the-website\">Pair the pages on the website</a></li><li><a href=\"#review-each-edition-as-a-reader\">Review each edition as a reader</a></li>"
r1_href: "/stablo/posts/plan-a-print-run-from-orders/"
r1_title: "Plan a print run with real orders"
r1_cat: "Publishing"
r1_cat_href: "/stablo/topics/publishing/"
r1_author: "Nora Lindqvist"
r1_date: "21 August 2026"
r1_iso: "2026-08-21"
r1_excerpt: "Use preorders, shop orders and full quotes to choose a print run that fits a small magazine’s real readers."
r2_href: "/stablo/posts/give-photographs-room/"
r2_title: "Give a magazine’s photographs room"
r2_cat: "Photography"
r2_cat_href: "/stablo/topics/photography/"
r2_author: "Nora Lindqvist"
r2_date: "12 August 2026"
r2_iso: "2026-08-12"
r2_excerpt: "Use image selection, captions and cropping to tell an editorial story in print or on a narrow screen."
---

Give the two editions a shared outline before commissioning the articles. Decide which interviews will be translated, which will be written twice, and where readers should be able to switch languages. Reserve space for longer captions and headings before the first layout proof, because a translation rarely fits the space its original was given.

## Agree the outline first

A bilingual issue is two editions that share a structure, not one edition and its copy. Write the running order once, with a line for each story that says who writes it, who translates it and which language it starts in. Both editors sign off the outline before anyone is commissioned.

> Two editions that share a structure, not one edition and its copy.

## Keep the handoff small

Give translators one document per story, holding:

1. the approved text and its headline;
2. a glossary of names, places and recurring terms;
3. the image captions and credits.

Mark headlines and standfirsts as editable so each edition can lead with wording that fits its readers. A literal translation of a pun helps nobody.

## Pair the pages on the website

Online, each story and its translation should point to each other, so a reader can switch language without starting again from the cover. On a site built with a static site generator, that usually means giving both files the same key in their front matter. This demo pairs its pages that way:

```yaml
# posts/one-issue-two-languages.md
translation_key: "post-3"
language: "en-GB"

# fr/posts/un-numero-en-deux-langues.md
translation_key: "post-3"
language: "fr-FR"
```

The generator then links the pair for readers and declares it to search engines with hreflang, so each audience finds the edition written for it.

## Review each edition as a reader

Before publishing, read each edition from its own cover. Check that the index, stories and captions are complete in that language, that the language links work from a story as well as from the cover, and that both editions show the same publication date. A missing caption is easy to overlook when you compare the two side by side, and obvious when you read one alone.
