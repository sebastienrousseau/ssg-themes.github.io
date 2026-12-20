---
name: "Opensource"
short_name: "Opensource"
title: "Accessibility of this website | Opensource"
description: "How the Opensource site keeps its install commands, reference tables and menus usable with any input or assistive technology, and how to report a barrier."
keywords: "accessibility, WCAG, keyboard, screen reader"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "yearly"
eyebrow: "Accessibility"
headline: "Using the Opensource site with any device"
lead: "The install commands, reference tables and menus here should work with a keyboard, a screen reader or a magnifier."
crumb_label: "Accessibility"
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
translation_key: "accessibility"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
## What does the site do?

- Text colour pairs, the terracotta accent on links and buttons included,
  are checked at a contrast ratio of at least 7:1, and borders and focus
  rings at 3:1, in light and dark mode. The build stops if one falls short.
- Commands and terminal output are text, never screenshots, so a screen
  reader can read them and you can select them. The Copy buttons announce
  when a command is on the clipboard, and are hidden when scripting is off.
- Reference tables, such as the [command reference](/documentation/),
  have header rows.
- The header menu works without JavaScript. On small screens it is a
  disclosure button that announces its expanded state, and Escape closes it.
- Motion is limited to a short slide as tiles scroll into view, and it is
  off when your system asks for reduced motion.
- Every page has a skip link, one level-one heading and a language
  attribute, and the header offers light, dark and system themes.

## How is it checked?

Every build of the site runs the contrast check and the site generator's
audit, which includes its WCAG checks.

## How do I report a barrier?

Use the [contact form](/contact/). Name the page and what you were trying
to do, such as copying a command or reading a table, so the maintainers
can reproduce it.
