---
name: "Opensource"
short_name: "Opensource"
title: "Command reference for opensource | Opensource"
description: "Reference for the opensource command line: every subcommand, global option, exit code and setting in the opensource.toml configuration file."
keywords: "command reference, options, exit codes, opensource.toml"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Reference"
headline: "The opensource command line"
lead: "Every subcommand and option, as opensource --help prints them."
nav_reference: "true"
crumb_label: "Command reference"
prev_href: "getting-started/"
prev_label: "Getting started"
next_href: "migration/"
next_label: "Migration guide"
docs_nav: "true"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
issue_url: "https://example.com/opensource/source/issues/new"
pager: "true"
edit_url: "https://example.com/opensource/source/edit/main/docs/documentation.md"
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
translation_key: "documentation"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
## Subcommands

| Command | What it does |
| :--- | :--- |
| `opensource init <DIR>` | Set up a new project in a directory |
| `opensource build` | Build the project into the output directory |
| `opensource check` | Run every check without writing output |
| `opensource release` | Build release packages with sums and signatures |

## Global options

| Option | Meaning |
| :--- | :--- |
| `-c, --config <FILE>` | Configuration file, `opensource.toml` by default |
| `-o, --output <DIR>` | Output directory |
| `-j, --jobs <N>` | Number of threads |
| `-q, --quiet` / `--verbose` | Less or more output |
| `--json` | Machine-readable output |

## Exit codes

| Code | Meaning |
| :--- | :--- |
| `0` | Success, or findings below the `fail_on` level |
| `1` | A finding reached the `fail_on` level |
| `2` | The command line or the configuration file is invalid |

## Configuration file

```toml
name = "my-project"
output_dir = "dist"

[check]
fail_on = "error"
links = true
images_need_alt = true
```

| Key | Default | Meaning |
| :--- | :--- | :--- |
| `name` | directory name | Project name used in package names |
| `output_dir` | `dist` | Where `opensource build` writes |
| `check.fail_on` | `error` | Lowest level that fails: `warning` or `error` |
| `check.links` | `true` | Check internal links |
| `check.images_need_alt` | `true` | Require a text alternative on images |
