---
name: "Launch"
short_name: "Launch"
title: "Changelog: recent Launch releases | Launch"
description: "What changed in recent releases of Launch, from the first stable version to the subcommands of version 2. The entries are sample copy."
keywords: "launch changelog, release notes"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "Recent Launch releases"
lead: "A summary of the project's changelog. The entries below are samples to replace."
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

## Version 2.1.0

- **Added:** `launch check --json` prints machine-readable results.
- **Fixed:** a build no longer stops when a directory is empty.

## Version 2.0.0

- **Changed:** subcommands such as `launch build` and `launch check`
  replace the version 1 flags. The old flags still run with a warning; the
  [migration guide](/migration/) maps each one.
- **Changed:** the default output directory is now `dist/`.
- **Added:** plugins run in the order the configuration lists them.

## Version 1.0.0

- **First stable release.** The command line and the configuration file
  are covered by Semantic Versioning from this release on.
