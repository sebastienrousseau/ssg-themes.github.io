---
title: "Sablo changelog: releases 2.3.0 to 2.4.0 | Sablo manual"
description: "What changed in each Sablo release, newest first, in Keep a Changelog format: additions, changes and fixes for 2.3 and 2.4."
keywords: "sablo changelog, release notes, versions"
layout: "page"
schema_type: "Article"
headline: "Sablo changelog"
date: "2026-12-18"
language: "en-GB"
locale: "en_GB"
schema: "page"
changefreq: "monthly"
item_pub_date: "Fri, 18 Dec 2026 08:00:00 +0000"
last_build_date: "Fri, 18 Dec 2026 08:00:00 +0000"
robots: "index, follow"
name: "Sablo manual"
short_name: "Sablo"
author: "The Sablo maintainers"
hreflang: "en"
brand_label: "Sablo manual"
site_description: "The manual for Sablo, a fictional command-line tool that snapshots a project folder and restores any file from any snapshot. Sample content for the Manual theme."
logo: ""
favicon: ""
icon_apple: ""
img_origin: ""
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "The home page of the Sablo manual, a sample software manual"
org_type: "Organization"
org_name: "The Sablo maintainers"
org_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Manual and sample published under the MIT licence."
footer_note: "Sablo is a fictional tool: this manual is sample content that shows how the Manual theme lays out software documentation."
llms_url: "/llms.txt"
crumb_ld: "true"
nav_1_label: "Get started"
nav_1_url: "/start/"
nav_2_label: "Guides"
nav_2_url: "/guides/"
nav_3_label: "Concepts"
nav_3_url: "/concepts/"
nav_4_label: "Reference"
nav_4_url: "/reference/"
nav_5_label: "Changelog"
nav_5_url: "/changelog/"
nav_cta_label: "Install"
nav_cta_url: "/start/install/"
version_name: "Manual version:"
version_label: "v2.4"
version_1_label: "2.4 (latest)"
version_1_url: "/"
version_1_cur: " aria-current=\"true\""
version_2_label: "Earlier versions: release notes"
version_2_url: "/changelog/"
version_2_cur: ""
repo_url: "https://example.com/source/"
repo_label: "Sablo source code"
foot_a_title: "Manual"
foot_a_1_label: "Get started"
foot_a_1_url: "/start/"
foot_a_2_label: "Guides"
foot_a_2_url: "/guides/"
foot_a_3_label: "Concepts"
foot_a_3_url: "/concepts/"
foot_a_4_label: "Reference"
foot_a_4_url: "/reference/"
foot_a_5_label: "Changelog"
foot_a_5_url: "/changelog/"
foot_b_title: "Project"
foot_b_1_label: "Source code"
foot_b_1_url: "https://example.com/source/"
foot_b_2_label: "Report a problem"
foot_b_2_url: "https://example.com/issues/"
foot_b_3_label: "Security policy"
foot_b_3_url: "https://example.com/security/"
foot_b_4_label: "Licence (MIT)"
foot_b_4_url: "https://example.com/licence/"
foot_c_title: "This site"
foot_c_1_label: "Privacy"
foot_c_1_url: "/privacy/"
foot_c_2_label: "llms.txt"
foot_c_2_url: "/llms.txt"
foot_c_3_label: "RSS"
foot_c_3_url: "/rss.xml"
foot_c_4_label: "Sitemap"
foot_c_4_url: "/sitemap.xml"
nav_1_cur: ""
nav_2_cur: ""
nav_3_cur: ""
nav_4_cur: ""
nav_5_cur: " aria-current=\"true\""
---
Every release of Sablo, newest first. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the version numbers follow [Semantic Versioning](https://semver.org/). Sablo is fictional; these entries are sample content.

## 2.4.0 (2 December 2026)

### Added

- `sablo check --unlock` removes a lock left behind by a crashed process.
- `sablo list --path` shows only snapshots that changed a given path.

### Changed

- `sablo snap` exits with code 0 and stores nothing when the folder is unchanged.

## 2.3.1 (4 October 2026)

### Fixed

- `sablo prune --dry-run` no longer counts the newest snapshot twice.

## 2.3.0 (9 September 2026)

### Added

- Retention rules in the `[keep]` table and the `sablo prune` command.
