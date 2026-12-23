---
name: "Opensource"
short_name: "Opensource"
title: "Verifying releases and reporting flaws | Opensource"
description: "How to check an Opensource package with its SHA-256 sum and OpenPGP signature before you run it, which versions get fixes, and how to report a flaw."
keywords: "verify download, checksum, signature, security policy"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide"
headline: "Check what you install"
lead: "Every package can be checked before it runs, and security reports go privately to the maintainers."
nav_security: "true"
crumb_label: "Verifying releases"
prev_href: "migration/"
prev_label: "Migration guide"
docs_nav: "true"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
issue_url: "https://example.com/opensource/source/issues/new"
pager: "true"
edit_url: "https://example.com/opensource/source/edit/main/docs/security.md"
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
translation_key: "security"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
## Check a download

Each package in a release has two companions: a `.sha256` file and an
OpenPGP `.asc` signature. Check both before you unpack it:

```bash
sha256sum -c opensource-linux-x86_64.tar.gz.sha256

gpg --import KEYS.asc
gpg --verify opensource-linux-x86_64.tar.gz.asc \
             opensource-linux-x86_64.tar.gz
```

The signing keys are in `KEYS.asc` at the root of the source repository.
The install script runs the same two checks for you.

## Supported versions

| Version | Security fixes |
| :--- | :--- |
| 2.1 | Yes |
| 2.0 | Until 2.2 is released |
| 1.x | No |

## Report a vulnerability

Write to security@example.com with a description, the steps to reproduce
it and the version affected. Please do not open a public issue. The
machine-readable contact details are in
[/.well-known/security.txt](/.well-known/security.txt).
