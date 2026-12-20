---
title: "Made with Static Site Generator | Accounting"
description: "How the Accounting statement-library sample is built: Static Site Generator compiles its camt.053 guides to HTML and Skeletonic sets the base styles."
keywords: "static site generator, Skeletonic, how this site is built"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/accounting/made-with-static-site-generator/"
permalink: "https://example.com/made-with-static-site-generator/"
name: "Accounting"
short_name: "Accounting"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Colophon"
headline: "How the Accounting site is put together"
subtitle: "The generator behind the pages, and the stylesheet under the theme."
last_reviewed: "2026-12-08"
banner_alt: "Printed charts, a pen and a tablet on a meeting-room table"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
brand_name: "Accounting"
site_origin: "https://example.com"
social_image: "https://cloudcdn.pro/stocks/images/corporate-finance-1200.webp"
social_image_alt: "Printed charts, a pen and a tablet on a meeting-room table"
publisher_type: "Organization"
publisher_name: "Example Co"
publisher_url: "https://example.com/"
app_id: "app"
app_description: "A sample library, CLI and REST API that read ISO 20022 camt.052, camt.053 and camt.054 bank statements, find entries by return reason code and generate reversing entries validated against the ISO 20022 XSD."
app_language: "Python"
app_license: '["https://opensource.org/licenses/MIT"]'
repo_url: "https://example.com/source"
repo_label: "Source"
package_url: "https://example.com/packages/yourlib/"
package_label: "Package index"
footer_status: "Open source · MIT"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "Example Co"
licence_note: "Sample content under the MIT licence."
bookmark_key: "statement:bookmarks"
---

## Pages compiled ahead of time

Every guide on this site, from reading a camt.053 statement to finding
entries by return reason code, starts as a Markdown file. [Static Site
Generator](https://static-site-generator.com/) turns those files and the
Accounting theme's templates into plain HTML before anything is
published, so a visit fetches finished pages and runs no server code.
The generator is open source; its code lives in the [Static Site
Generator repository on
GitHub](https://github.com/sebastienrousseau/static-site-generator).

## The stylesheet underneath

[Skeletonic](https://skeletonic.com/) supplies the base layer: the type
scale, spacing and colour tokens every page shares. The Accounting
theme adds its own styles on top for the statement tables, the code
samples and the reduced-motion switch in the footer.

## What that means for readers

The site sets no cookies and runs no analytics, as the
[privacy page](/privacy/) explains. Accounting itself is a fictional sample
library; the pages show how a finance tool's documentation could look.

Browse the other designs in the [SSG themes
gallery](https://themes.static-site-generator.com/).
