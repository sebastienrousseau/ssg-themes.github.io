---
name: "Opensource"
short_name: "Opensource"
title: "Made with Static Site Generator | Opensource"
description: "Opensource's install line, release notes and docs pages are built by Static Site Generator and styled with Skeletonic, then checked in CI before deploy."
keywords: "static site generator, skeletonic, colophon"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "yearly"
eyebrow: "Colophon"
headline: "How the Opensource site is built"
lead: "Plain Markdown in, a checked static site out."
crumb_label: "Colophon"
brand_name: "Opensource"
nav_extra_label: "Changelog"
nav_extra_url: "/changelog/"
nav_install_label: "Download v2.1.0"
nav_install_href: "#download"
nav_repo_label: "Opensource source code"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Opensource"
app_description: "A free, open-source desktop app and command-line tool that builds a project, checks the result and signs every release."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "GBP"
repo_url: "https://example.com/opensource/source/"
repo_label: "Source code"
package_url: "https://example.com/opensource/download/"
package_label: "Downloads"
api_url: "https://example.com/opensource/api/"
author_name: "The Opensource maintainers"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Migration guide"
licence_href: "terms/#the-mit-licence"
footer_tagline: "A free, open-source app and command line that builds, checks and signs releases. MIT licensed, and it will stay free."
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "The Opensource maintainers"
licence_note: "Opensource is a fictional sample project, free and open source under the MIT licence."
app_license: '"https://opensource.org/licenses/MIT"'
translation_key: "made-with-static-site-generator"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## What is it made from?

Each page is a Markdown file. [Static Site Generator](https://static-site-generator.com/)
(SSG) turns it into HTML with this theme. The generator is an open-source
Rust project too, with its issues and releases in
[its repository on GitHub](https://github.com/sebastienrousseau/static-site-generator).

The share card image comes from cloudcdn.pro. The site's own server sends
everything else.

## Where does the styling come from?

[Skeletonic](https://skeletonic.com/), a small CSS framework, lays out the
install box, the badges, the docs menu and the page links. Opensource adds
its own colours.

## What runs before a deploy?

CI builds every change and checks the colour contrast. Then it runs the
generator's quality checks on links, metadata, accessibility, security
headers and file hashes. A failure stops the deploy, the same way
`opensource check` stops a release.

## Can I use this theme?

Yes. Opensource is a sample project, and you can find its theme in
[the SSG themes gallery](https://themes.static-site-generator.com/).
