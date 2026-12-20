---
name: "Launch"
short_name: "Launch"
title: "Command line reference for launch | Launch"
description: "Reference for the launch command line: every subcommand, its options and the settings in the configuration file."
keywords: "launch command reference, options, configuration"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Reference"
headline: "The launch command line"
lead: "Every subcommand and option, as printed by launch --help."
nav_reference: "true"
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
## Subcommands

| Command | What it does |
| :--- | :--- |
| `launch init` | Set up a new project in a directory |
| `launch build` | Build the project into the output directory |
| `launch check` | Run every check without writing output |
| `launch release` | Build release packages with checksums and signatures |

## Options

| Option | Meaning |
| :--- | :--- |
| `-c, --config <FILE>` | Configuration file |
| `-o, --output <DIR>` | Output directory |
| `-j, --jobs <N>` | Number of threads |
| `-q, --quiet` / `--verbose` | Less or more output |
| `--json` | Machine-readable output |

## Configuration file

```toml
name = "my-project"
output_dir = "dist"

[check]
fail_on = "error"
```
