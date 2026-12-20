---
name: "Launch"
short_name: "Launch"
title: "Accessibility of the Launch docs site | Launch"
description: "How the Launch site keeps its commands, reference tables and menus usable with any input or assistive technology, and how to report a barrier."
keywords: "launch accessibility, accessibility statement"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibility"
headline: "Using the Launch docs with any device"
lead: "The commands, reference tables and menus on this site should work with a keyboard, a screen reader or a magnifier."
brand_mark: "L"
brand_name: "Launch"
nav_extra_label: "Changelog"
nav_extra_url: "/changelog/"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Launch"
app_description: "A command-line developer tool that builds a project and checks the result before it ships."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
repo_url: "https://example.com/opensource/source/"
repo_label: "Source code"
package_url: "https://example.com/opensource/download/"
package_label: "Download Launch"
api_url: "https://example.com/opensource/api/"
author_name: "The maintainers"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Migration guide"
foot_feature_1_anchor: "fast-builds"
foot_feature_1_label: "Fast builds"
foot_feature_2_anchor: "checks-before-you-ship"
foot_feature_2_label: "Checks"
foot_feature_3_anchor: "plain-configuration"
foot_feature_3_label: "Configuration"
foot_feature_4_anchor: "signed-releases"
foot_feature_4_label: "Signed releases"
foot_feature_5_anchor: "plugins"
foot_feature_5_label: "Plugins"
foot_feature_6_anchor: "runs-anywhere"
foot_feature_6_label: "Platforms"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "The maintainers"
licence_note: "Launch is free software under the MIT licence."
app_license: '"https://opensource.org/licenses/MIT"'
---

## What does the site do?

- Text colour pairs, the terracotta accent on links and buttons included,
  are checked at a contrast ratio of at least 7:1, and borders and focus
  rings at 3:1, in light and dark mode. The build stops if one falls short.
- Commands and terminal output are text in code blocks, never screenshots,
  so a screen reader can read them and you can copy them.
- Reference tables, such as the [command reference](/documentation/) and
  the [migration table](/migration/), have header rows.
- The header menu works without JavaScript. On small screens it is a
  disclosure button that announces its expanded state, and Escape closes it.
- Every page has a skip link, one level-one heading and a language
  attribute, and the header offers light, dark and system themes.

## How is it checked?

Every build of the site runs the contrast check and the site generator's
audit, which includes its WCAG checks.

## How do I report a barrier?

Use the [contact form](/contact/). Name the page and what you were trying
to do, such as copying a command or reading a table, so the maintainers
can reproduce it.
