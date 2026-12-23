---
name: "CLI"
short_name: "CLI"
title: "Made with Static Site Generator | CLI"
description: "CLI's command reference and guides are compiled by Static Site Generator and set in Skeletonic, with the brand held in front matter, not layouts."
keywords: "static site generator, skeletonic, cli theme, colophon"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "made-with-static-site-generator"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "How the CLI site is built"
lead: "Static pages generated in Rust, with the brand kept in front matter."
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
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## The generator

CLI's command reference, guides and changelog start as Markdown.
[Static Site Generator](https://static-site-generator.com/) (SSG) turns
them into static HTML with the CLI theme's layouts. SSG is a free generator
written in Rust, and it also writes a sitemap and an RSS feed. Its
code lives in [the Static Site Generator repository](https://github.com/sebastienrousseau/static-site-generator).

## The stylesheet underneath

The sticky top bar, the menu panels and the code blocks sit on
[Skeletonic](https://skeletonic.com/). It is a small CSS framework that the
theme loads before its own styles, in light and dark.

## Where the brand lives

The layouts hold no product name. CLI's name, links, menu panels and
footer columns come from each page's front matter. The same layouts can
carry another command-line tool's brand with no change.

## What each build checks

Before each release, the build measures colour contrast in both schemes
and follows every link. It checks the structured data and makes sure no
page loads anything from another host. CLI is sample content. The theme
itself is one of many in
[the SSG themes gallery](https://themes.static-site-generator.com/).
