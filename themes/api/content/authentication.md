---
title: "Authenticate with Smalt API keys | Smalt"
description: "How Smalt API keys work: test and live prefixes, the bearer header, keeping keys out of browsers, rotating a key and the 401 and 403 responses."
keywords: "smalt api key, bearer token, authentication, key rotation"
layout: "doc"
language: "en"
translation_key: "authentication"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Guides"
headline: "Authentication"
lead: "Every request carries a secret key in its Authorization header."
prev_href: "/guides/"
prev_label: "Guides"
next_href: "/errors/"
next_label: "Errors and rate limits"
toc_1: "Test and live keys"
toc_1_id: "keys"
toc_2: "Send the key"
toc_2_id: "header"
toc_3: "Rotate a key"
toc_3_id: "rotate"
toc_4: "When a key fails"
toc_4_id: "failures"
crumb_ld: "true"
crumb_home_path: ""
crumb_parent_label: "Guides"
crumb_parent_url: "/guides/"
crumb_parent_path: "guides/"
edit_url: "https://example.com/source/edit/main/docs/authentication.md"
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
nav_2_cur: " aria-current=\"page\""
nav_3_label: "Concepts"
nav_3_url: "/formats/"
nav_3_cur: ""
nav_4_label: "Reference"
nav_4_url: "/reference/"
nav_4_cur: ""
nav_5_label: "Changelog"
nav_5_url: "/changelog/"
nav_5_cur: ""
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
side_3_cur: " aria-current=\"page\""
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
side_8_cur: ""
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

<h2 id="keys">Test and live keys</h2>

| Prefix | Use it for | Billed |
| :--- | :--- | :--- |
| `smalt_test_` | Development, CI and staging | No |
| `smalt_live_` | Production traffic | Yes |

Both kinds run the same checks and return the same responses. Checks made with a test key are deleted after 24 hours; checks made with a live key are kept for 30 days unless you [delete them](/reference/#delete-check).

<h2 id="header">Send the key</h2>

Pass the key as a bearer token. Requests over plain HTTP are refused, not redirected.

```bash
curl https://api.example.com/v1/fault-codes \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

The SDK reads `SMALT_API_KEY` from the environment, or takes the key as an argument:

```python
client = smalt.Client(api_key=os.environ["SMALT_API_KEY"])
```

Keys are secrets. Call Smalt from your server or your CI job, never from code that runs in a reader's browser, and keep keys out of version control.

<h2 id="rotate">Rotate a key</h2>

1. Create a second key next to the one you are replacing.
2. Deploy the new key and watch for requests still using the old one.
3. Revoke the old key. Requests that still send it get `401`.

Two keys can be active at once, so a rotation needs no downtime.

<h2 id="failures">When a key fails</h2>

| Status | Error code | Meaning |
| :--- | :--- | :--- |
| `401` | `key_missing` | No Authorization header was sent |
| `401` | `key_invalid` | The key is unknown or has been revoked |
| `403` | `key_mode` | A test key tried to read a check made with a live key, or the reverse |

Every error body has the same shape; see [errors and rate limits](/errors/).
