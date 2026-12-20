---
title: "Changelog and API versions of Smalt | Smalt"
description: "Every dated version of the Smalt sample API, what each added, changed or deprecated, and how to pin a version and upgrade one request at a time."
keywords: "smalt changelog, api versioning, release notes, deprecations"
layout: "doc"
language: "en"
translation_key: "changelog"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "Smalt API changelog"
lead: "Dated API versions, newest first, in the Keep a Changelog format."
prev_href: "/reference/"
prev_label: "API reference"
next_href: "/status/"
next_label: "Status"
toc_1: "Versioning"
toc_1_id: "versioning"
toc_2: "2026-11-01"
toc_2_id: "v2026-11-01"
toc_3: "2026-06-15"
toc_3_id: "v2026-06-15"
toc_4: "2026-02-01"
toc_4_id: "v2026-02-01"
crumb_ld: "true"
crumb_home_path: ""
edit_url: "https://example.com/source/edit/main/docs/changelog.md"
name: "Smalt"
short_name: "Smalt"
author: "Smalt maintainers"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: "/assets/logo.svg"
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "API theme home page: a navy banner with a first request in cURL and its JSON response"
org_type: "Organization"
org_name: "Smalt maintainers"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Smalt Python SDK"
software_description: "The client library for Smalt, a fictional sample HTTP API that checks markup documents and returns each fault with its line, column and a stable code."
software_language: "Python"
software_platforms: "Python 3.10+"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.4.0"
app_name: ""
app_path: ""
app_os: ""
lang_1_label: "English"
lang_1_code: "en"
lang_1_url: "/"
lang_1_current: " aria-current=\"true\""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/"
lang_2_current: ""
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Colour theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_docs_nav: "Documentation sections"
label_crumbs: "Breadcrumb"
label_pager: "Page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_copy_md: "Copy Markdown"
label_copy_md_title: "Copy this page as Markdown"
label_copied: "Copied"
label_copy_code: "Copy"
label_updated: "Last updated"
label_edit: "Edit this page"
label_report: "Report a problem"
report_url: "https://example.com/source/issues/new"
doc_badge_label: "API version"
doc_badge: "2026-11-01"
label_llms_title: "Documentation index for AI agents"
llms_url: "/llms.txt"
nav_home: "Home"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_1_cur: ""
nav_2_label: "Guides"
nav_2_url: "/guides/"
nav_2_cur: ""
nav_3_label: "Concepts"
nav_3_url: "/formats/"
nav_3_cur: ""
nav_4_label: "Reference"
nav_4_url: "/reference/"
nav_4_cur: ""
nav_5_label: "Changelog"
nav_5_url: "/changelog/"
nav_5_cur: " aria-current=\"page\""
nav_cta_label: "Get an API key"
nav_cta_url: "/getting-started/#key"
side_1_label: "Quickstart"
side_1_url: "/getting-started/"
side_1_cur: ""
side_2_label: "Guides"
side_2_url: "/guides/"
side_2_cur: ""
side_3_label: "Authentication"
side_3_url: "/authentication/"
side_3_cur: ""
side_4_label: "Errors and rate limits"
side_4_url: "/errors/"
side_4_cur: ""
side_5_label: "Playground"
side_5_url: "/playground/"
side_5_cur: ""
side_6_label: "Concepts"
side_6_url: "/formats/"
side_6_cur: ""
side_7_label: "API reference"
side_7_url: "/reference/"
side_7_cur: ""
side_8_label: "Changelog"
side_8_url: "/changelog/"
side_8_cur: " aria-current=\"page\""
side_9_label: "Status"
side_9_url: "/status/"
side_9_cur: ""
foot_1_label: "Quickstart"
foot_1_url: "/getting-started/"
foot_2_label: "Guides"
foot_2_url: "/guides/"
foot_3_label: "Concepts"
foot_3_url: "/formats/"
foot_4_label: "API reference"
foot_4_url: "/reference/"
foot_5_label: "Changelog"
foot_5_url: "/changelog/"
fc2_h: "Resources"
fc2_1_label: "Status"
fc2_1_url: "/status/"
fc2_2_label: "Playground"
fc2_2_url: "/playground/"
fc2_3_label: "Errors and rate limits"
fc2_3_url: "/errors/"
fc3_h: "Legal"
fc3_1_label: "Licence"
fc3_1_url: "/licence/"
fc3_2_label: "Security policy"
fc3_2_url: "/.well-known/security.txt"
footer_note: "Smalt is a fictional HTTP API that demonstrates this theme: no request on these pages reaches a real service. The sample content is published under the MIT licence."
---

<h2 id="versioning">Versioning</h2>

Each API version is named by its release date. A key uses the version that was current when it was created, so a new release never changes a response you already parse. To try a newer version on one request, send it in a header:

```bash
curl https://api.example.com/v1/checks \
  -H "Authorization: Bearer $SMALT_API_KEY" \
  -H "Smalt-Version: 2026-11-01" \
  -d '{"document": "<svg/>", "format": "svg"}'
```

When every request works on the new version, upgrade the key in your account. In this sample, a version is supported for 12 months after the next one ships.

<h2 id="v2026-11-01">2026-11-01</h2>

### Added

- `svg` format for `POST /v1/checks`.
- `RateLimit-Limit`, `RateLimit-Remaining` and `RateLimit-Reset` headers on every response.

### Changed

- `column` counts characters rather than bytes, so positions match what an editor shows for non-ASCII text.

### Deprecated

- The `X-Smalt-Remaining` header. It is removed in the next version.

<h2 id="v2026-06-15">2026-06-15</h2>

### Added

- `GET /v1/fault-codes`.
- `Idempotency-Key` on `POST` requests.
- `metadata` on checks.

### Fixed

- `starting_after` no longer skips a check created in the same second as the cursor.

<h2 id="v2026-02-01">2026-02-01</h2>

### Added

- First stable version: create, retrieve, list and delete checks, with the `xml` and `feed` formats.
