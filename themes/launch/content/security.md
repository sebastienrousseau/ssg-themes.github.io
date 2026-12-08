---
name: "Your tool"
short_name: "Your tool"
title: "Security and release verification | Your tool"
description: "How to check a release of Your tool before you run it, and how to report a vulnerability."
keywords: "security, verify release, signature, report vulnerability"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "Check what you install"
lead: "Every release can be checked before it runs."
nav_security: "true"
brand_mark: "yt"
brand_name: "Your tool"
nav_extra_label: "Changelog"
nav_extra_url: "/changelog/"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Your tool"
app_description: "A command-line developer tool that builds a project and checks the result before it ships."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
repo_url: "https://example.com/your-tool/source/"
repo_label: "Source code"
package_url: "https://example.com/your-tool/download/"
package_label: "Download your-tool"
api_url: "https://example.com/your-tool/api/"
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
licence_note: "Your tool is free software under the MIT licence."
app_license: '"https://opensource.org/licenses/MIT"'
---
## How do I check a download?

Each package in a release has two companions: a `.sha256` file and an
OpenPGP `.asc` signature.

```bash
sha256sum -c your-tool-linux-x86_64.tar.gz.sha256

gpg --import KEYS.asc
gpg --verify your-tool-linux-x86_64.tar.gz.asc \
             your-tool-linux-x86_64.tar.gz
```

## Which versions get security fixes?

The latest release. Say here which versions your project supports.

## How do I report a vulnerability?

Write to security@example.com with a description, steps to reproduce and
the version affected. Do not open a public issue. Machine-readable contact
details are in [/.well-known/security.txt](/.well-known/security.txt).
