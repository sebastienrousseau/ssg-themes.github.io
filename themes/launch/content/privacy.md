---
name: "ssg"
short_name: "ssg"
title: "Privacy | Static Site Generator"
description: "What happens to your data on static-site-generator.com: hosting on Cloudflare, the contact form, and the theme preference stored in your browser."
keywords: "static-site-generator.com privacy policy"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Privacy"
headline: "What this site collects"
lead: "Very little, and nothing that identifies you unless you send a message."
---
## What does the site itself store?

Only your choice of light, dark or system theme, saved in your browser's
local storage so the next page uses it. The site sets no cookies and runs no
analytics.

## Who hosts it?

The site is served by Cloudflare, which processes the technical data any
web request carries, such as your IP address, under Cloudflare's own privacy
policy. Images such as the logo come from cloudcdn.pro, which receives the
same technical data when your browser fetches them.

## What happens to a message I send?

The contact form posts to Formspree, which delivers it by email. Your name,
email address and message are used only to reply to you.

## Does ssg send data anywhere?

`ssg build` works on local files. `ssg deploy` uploads your site to the
host you choose, and `ssg audit --no-skip-network` requests the external
links it checks.
