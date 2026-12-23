---
name: "CLI"
short_name: "CLI"
title: "Getting started: install, authenticate, clone | CLI"
description: "Install the sample tool, give it a token and clone your first account."
keywords: "install, first clone, getting started"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "From install to an organised workspace"
lead: "Three steps: install, authenticate, clone."
nav_docs: "true"
brand_name: "CLI"
brand_word: "CLI"
app_id: "app"
app_name: "cli"
app_alternate_name: "CLI"
app_os: "macOS, Linux, Windows"
app_language: "Go"
app_license_url: "https://opensource.org/licenses/MIT"
repo_url: "https://example.com/source/"
download_url: "https://example.com/download/"
docs_url: "https://example.com/docs/"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
form_origin: "https://example.com"
nav_feature_1_path: "features/#organised-layout"
nav_feature_2_path: "features/#smart-syncing"
nav_feature_3_path: "features/#mirroring"
nav_feature_4_path: "mcp-server/"
nav_use_case_1_path: "use-cases/#many-repositories"
nav_use_case_2_path: "use-cases/#coding-agents"
nav_use_case_3_path: "use-cases/#moving-hosts"
nav_use_case_4_path: "use-cases/#unattended-syncs"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "examples/"
nav_doc_4_path: "architecture/"
footer_feature_1_path: "features/#organised-layout"
footer_feature_2_path: "features/#smart-syncing"
footer_feature_3_path: "features/#exec-mode"
footer_feature_4_path: "features/#mirroring"
footer_feature_5_path: "mcp-server/"
footer_feature_6_path: "features/#symbol-lookup"
footer_doc_1_path: "documentation/"
footer_doc_2_path: "examples/"
footer_doc_3_path: "architecture/"
footer_doc_4_path: "benchmarks/"
app_description: "A command-line tool and MCP server that clones repositories from many Git hosts into one organised local layout and keeps them in sync."
repo_label: "Source code"
docs_label: "User manual"
nav_feature_1_title: "Organised layout"
nav_feature_1_desc: "Every clone at a predictable path."
nav_feature_2_title: "Smart syncing"
nav_feature_2_desc: "Skips the pull when nothing changed."
nav_feature_3_title: "Mirroring"
nav_feature_3_desc: "Push the tree to other Git hosts."
nav_feature_4_title: "MCP server"
nav_feature_4_desc: "Your local clones, read-only, for agents."
nav_use_case_1_title: "Hundreds of repositories"
nav_use_case_1_desc: "One command for every clone you own."
nav_use_case_2_title: "Coding agents"
nav_use_case_2_desc: "Search code across every repository."
nav_use_case_3_title: "Moving between hosts"
nav_use_case_3_desc: "Keep a mirror wherever you need one."
nav_use_case_4_title: "Unattended syncs"
nav_use_case_4_desc: "Scheduled runs that never hang."
nav_doc_1_title: "Getting started"
nav_doc_1_desc: "Install, then clone and organise."
nav_doc_2_title: "Command reference"
nav_doc_2_desc: "Every subcommand and its flags."
nav_doc_3_title: "Examples"
nav_doc_3_desc: "Commands you can copy."
nav_doc_4_title: "How it works"
nav_doc_4_desc: "One run, step by step."
footer_feature_1_label: "Organised layout"
footer_feature_2_label: "Smart syncing"
footer_feature_3_label: "Exec mode"
footer_feature_4_label: "Mirroring"
footer_feature_5_label: "MCP server"
footer_feature_6_label: "Symbol lookup"
footer_doc_1_label: "Command reference"
footer_doc_2_label: "Examples"
footer_doc_3_label: "How it works"
footer_doc_4_label: "Performance"
footer_tagline: "Sample content for the CLI theme."
nav_install_label: "Install v2.4.0"
nav_install_href: "getting-started/#install"
app_price_currency: "GBP"
docs_nav: "true"
cur_start: "true"
crumb_label: "Getting started"
edit_url: "https://example.com/source/edit/main/docs/getting-started.md"
issue_url: "https://example.com/source/issues/new"
next_href: "examples/"
next_label: "Examples"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
<h2 id="requirements">Requirements</h2>

macOS 13 or later, Linux (glibc or musl) or Windows 10 or later, on x86-64
or arm64. CLI needs Git 2.30 or later and a token for each Git host you
clone from.

<h2 id="install">1. Install</h2>

macOS and Linux:

```bash
curl -fsSL https://example.com/install.sh | sh
```

Windows (PowerShell):

```powershell
irm https://example.com/install.ps1 | iex
```

Homebrew:

```bash
brew install example/tap/cli
```

## 2. Authenticate

```bash
export CLI_TOKEN=your-token
```

## 3. Clone

```bash
cli plan your-account
cli clone your-account
```

`plan` shows what would happen without touching the disk. The
[examples](/examples/) cover more.
