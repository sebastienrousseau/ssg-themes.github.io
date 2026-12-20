---
name: "Launch"
short_name: "Launch"
title: "Migrating from Launch 1 to Launch 2 | Launch"
description: "How the version 1 command line of Launch maps to the version 2 subcommands, and how long the old flags keep working."
keywords: "launch migration, upgrade, legacy flags"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "From version 1 flags to version 2 subcommands"
lead: "The command line changed in version 2. The old flags still work, with a warning."
nav_migration: "true"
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
## What changed?

Version 2 replaced the single command with its flags by subcommands. The
old forms still run and print a deprecation warning.

## How do the old flags map to the new commands?

| Version 1 command | Current command |
| :--- | :--- |
| `launch --new my-project` | `launch init my-project` |
| `launch -o dist` | `launch build -o dist` |
| `launch --validate` | `launch check` |

Move scripts and CI jobs to the subcommands before the old forms are
removed.
