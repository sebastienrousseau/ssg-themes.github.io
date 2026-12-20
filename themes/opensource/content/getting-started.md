---
name: "Corvane"
short_name: "Corvane"
title: "Getting started: install and first build | Corvane"
description: "Install Corvane, check the download, set up a project, build it and run the checks: from an empty machine to a checked project in five commands."
keywords: "install, getting started, tutorial, first build"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Tutorial"
headline: "Your first project with Corvane"
lead: "From nothing installed to a built and checked project. It takes five commands."
nav_docs: "true"
crumb_label: "Getting started"
next_href: "documentation/"
next_label: "Command reference"
docs_nav: "true"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
issue_url: "https://example.com/opensource/source/issues/new"
pager: "true"
edit_url: "https://example.com/opensource/source/edit/main/docs/getting-started.md"
brand_mark: "C"
brand_name: "Corvane"
nav_extra_label: "Changelog"
nav_extra_url: "/changelog/"
nav_install_label: "Install v2.1.0"
nav_install_href: "getting-started/#install-corvane"
nav_repo_label: "Corvane on GitHub"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Corvane"
app_description: "A free, open-source command-line tool that builds a project, checks the result and signs every release."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "GBP"
repo_url: "https://example.com/opensource/source/"
repo_label: "Source code"
package_url: "https://example.com/opensource/download/"
package_label: "Downloads"
api_url: "https://example.com/opensource/api/"
author_name: "The Corvane maintainers"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Migration guide"
licence_href: "terms/#the-mit-licence"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "The Corvane maintainers"
licence_note: "Corvane is a fictional sample project, free and open source under the MIT licence."
app_license: '"https://opensource.org/licenses/MIT"'
---
## Install Corvane

On Linux or macOS, the install script downloads the package for your
machine, checks its signature and puts `corvane` on your path:

```bash
curl -fsSL https://example.com/opensource/install.sh | sh
```

On Windows, in PowerShell:

```powershell
irm https://example.com/opensource/install.ps1 | iex
```

To install by hand instead, take the package for your platform from the
[downloads page](https://example.com/opensource/download/) and
[verify it](/security/#check-a-download) before you unpack it. Then confirm
the version:

```bash
corvane --version
```

## Start a project

```bash
corvane init my-project
cd my-project
```

`corvane init` writes a `corvane.toml` with working defaults.

## Build it

```bash
corvane build
```

## Check it

```bash
corvane check
```

Fix each finding it reports, then run it again. In CI, the non-zero exit
code stops the job for you.

## Next steps

Look up every option in the [command reference](/documentation/), or read
how releases are [signed and verified](/security/).
