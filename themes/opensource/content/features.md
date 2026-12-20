---
name: "Launch"
short_name: "Launch"
title: "Features: builds, checks and signed releases | Launch"
description: "What Launch does: incremental builds, checks before you ship, one plain configuration file, signed releases, plugins and every major platform."
keywords: "features, builds, checks, plugins"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What Launch does, and where it stops"
lead: "Each section says what the feature is and how to use it."
nav_features: "true"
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
## Fast builds

**`launch build` rebuilds only what a change affects**, and prints a
summary of what it wrote.

## Checks before you ship

**`launch check` runs every check and writes nothing.** It reports each
problem with a file and a line number, and exits non-zero when a finding
reaches the configured level, so it can stop a CI job.

```bash
launch check --json
```

## Plain configuration

**One TOML file holds every setting.** A new project starts with defaults
that work, and the [command reference](/documentation/#configuration-file)
lists the keys.

## Signed releases

**Every release package has a SHA-256 sum and an OpenPGP signature.** The
[security page](/security/#how-do-i-check-a-download) shows how to check
them.

## Plugins

**A plugin adds a step to the build.** Plugins run in the order the
configuration lists them.

## Runs anywhere

**One binary for Linux, macOS and Windows**, with nothing else to install.

## Where it stops

Say plainly what your product does not do, so readers can choose quickly.
