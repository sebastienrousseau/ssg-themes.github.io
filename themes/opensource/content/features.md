---
name: "Open Source"
short_name: "Open Source"
title: "Features: build, check and release | Open Source"
description: "What Open Source does at each step: incremental builds, checks that stop a CI job, signed release packages, plugins, platforms and its limits."
keywords: "features, incremental build, checks, signed releases, plugins"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What Open Source does, and where it stops"
lead: "Three jobs in the order you run them, then the ways to extend Open Source and the things it leaves to other tools."
nav_features: "true"
crumb_label: "Features"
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
## Build

**`opensource build` rebuilds only the files a change affects.** It keeps a
record of what each output came from, so a one-line edit rebuilds one
page rather than the project. When it finishes it prints a summary of
every file it wrote.

```bash
opensource build
```

## Check

**`opensource check` runs every check and writes nothing.** It reports each
problem with its file and line number and exits non-zero when a finding
reaches the level set in `fail_on`, so it can stop a CI job.

- **Configuration:** unknown keys and wrong types in `opensource.toml`.
- **Links:** every internal link resolves to a built file.
- **Images:** every image has a text alternative.

```bash
opensource check --json
```

## Release

**`opensource release` packages the build for each platform** and writes a
`.sha256` sum and an OpenPGP `.asc` signature beside every package. The
[verification guide](/security/#check-a-download) shows how a user checks
them.

## Extend with plugins

**A plugin adds a step to the build.** Plugins run in the order
`opensource.toml` lists them, and a failing plugin stops the build with its
own message.

## Platforms

**One self-contained binary for Linux, macOS and Windows**, on x86_64 and
arm64. Nothing else needs installing first.

## What Open Source does not do

- It does not deploy. Upload the release packages with the tool you
  already use.
- It does not host anything or run as a service.
- It does not send data over the network, except when the install script
  downloads a package you asked for.
