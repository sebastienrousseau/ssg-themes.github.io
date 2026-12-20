---
name: "Open Source"
short_name: "Open Source"
title: "Migrating from version 1 to version 2 | Open Source"
description: "How each version 1 flag of Open Source maps to a version 2 subcommand, how long the old flags keep working, and what to change in CI."
keywords: "migration, upgrade, version 2, subcommands"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "yearly"
eyebrow: "Guide"
headline: "From version 1 flags to version 2 subcommands"
lead: "The command line changed in version 2. The old flags still work, with a warning, until version 3."
nav_migration: "true"
crumb_label: "Migration guide"
prev_href: "documentation/"
prev_label: "Command reference"
next_href: "security/"
next_label: "Verifying releases"
docs_nav: "true"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
issue_url: "https://example.com/opensource/source/issues/new"
pager: "true"
edit_url: "https://example.com/opensource/source/edit/main/docs/migration.md"
brand_mark: "O"
brand_name: "Open Source"
nav_extra_label: "Changelog"
nav_extra_url: "/changelog/"
nav_install_label: "Install v2.1.0"
nav_install_href: "getting-started/#install-opensource"
nav_repo_label: "Open Source on GitHub"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Open Source"
app_description: "A free, open-source command-line tool that builds a project, checks the result and signs every release."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "GBP"
repo_url: "https://example.com/opensource/source/"
repo_label: "Source code"
package_url: "https://example.com/opensource/download/"
package_label: "Downloads"
api_url: "https://example.com/opensource/api/"
author_name: "The Open Source maintainers"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Migration guide"
licence_href: "terms/#the-mit-licence"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "The Open Source maintainers"
licence_note: "Open Source is a fictional sample project, free and open source under the MIT licence."
app_license: '"https://opensource.org/licenses/MIT"'
---
## What changed?

Version 2 replaced the single command and its flags with subcommands, and
the default output directory became `dist/`. The old forms still run and
print a deprecation warning.

## How do the old flags map to the new commands?

| Version 1 command | Version 2 command |
| :--- | :--- |
| `opensource --new my-project` | `opensource init my-project` |
| `opensource -o dist` | `opensource build -o dist` |
| `opensource --validate` | `opensource check` |

## What should I change in CI?

Replace each old form with its subcommand, then run the job once and
confirm no deprecation warning appears in the log. Version 3 removes the
old flags.
