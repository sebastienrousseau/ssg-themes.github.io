---
name: "Opensource"
short_name: "Opensource"
title: "Changelog: every release and its changes | Opensource"
description: "Every Opensource release, newest first, with its date and what was added, changed and fixed. Kept in the Keep a Changelog format."
keywords: "changelog, release notes, versions"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
eyebrow: "Changelog"
headline: "Opensource releases"
lead: "Newest first. Versions follow Semantic Versioning, and dates are in ISO 8601."
nav_extra_current: "true"
crumb_label: "Changelog"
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
translation_key: "changelog"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
## Unreleased

- **Added:** a `--since` option for `opensource check` that checks only files
  changed since a Git reference.

## 2.1.0, 2026-10-26

- **Added:** `opensource check --json` prints machine-readable results.
- **Changed:** the install script checks the signature before it unpacks.
- **Fixed:** a build no longer stops when a directory is empty.

## 2.0.0, 2026-06-02

- **Changed:** subcommands such as `opensource build` and `opensource check`
  replace the version 1 flags. The old flags still run with a warning; the
  [migration guide](/migration/) maps each one.
- **Changed:** the default output directory is now `dist/`.
- **Added:** plugins run in the order the configuration lists them.
- **Added:** the desktop app, a window over the same build, check and
  release steps, in every platform package.

## 1.0.0, 2025-11-14

- **Added:** the first stable release. The command line and the
  configuration file follow Semantic Versioning from here on.
