---
name: "Launch"
short_name: "Launch"
title: "Getting started: install and first build | Launch"
description: "Install Launch, set up a project, run a first build and check the result: from an empty machine to a built and checked project."
keywords: "launch, getting started, install, first build"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "Your first project with Launch"
lead: "From nothing installed to a built and checked project."
nav_docs: "true"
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
## How do I install it?

Install `launch` with your package manager, or download a release
package from the [download page](https://example.com/opensource/download/),
and check it as the [security page](/security/#how-do-i-check-a-download)
shows.

```bash
launch --version
```

## How do I start a project?

```bash
launch init my-project
cd my-project
```

## How do I build it?

```bash
launch build
```

## How do I check it?

```bash
launch check
```

Run the check before you ship, and fix each finding it reports.
