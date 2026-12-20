---
title: "Errors, retries and rate limits in Smalt | Smalt"
description: "The Smalt error object, every HTTP status the API returns, safe retries with Idempotency-Key, and the rate-limit headers to read before a 429."
keywords: "smalt errors, http status codes, rate limits, idempotency key, retries"
layout: "doc"
language: "en"
translation_key: "errors"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Guides"
headline: "Errors and rate limits"
lead: "How a request fails, how to retry it safely, and how fast you may send."
prev_href: "/authentication/"
prev_label: "Authentication"
next_href: "/playground/"
next_label: "Playground"
toc_1: "The error object"
toc_1_id: "object"
toc_2: "Status codes"
toc_2_id: "status"
toc_3: "Retry safely"
toc_3_id: "retries"
toc_4: "Rate limits"
toc_4_id: "limits"
crumb_ld: "true"
crumb_home_path: ""
crumb_parent_label: "Guides"
crumb_parent_url: "/guides/"
crumb_parent_path: "guides/"
edit_url: "https://example.com/source/edit/main/docs/errors.md"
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
side_3_cur: ""
side_4_label: "Errors and rate limits"
side_4_url: "/errors/"
side_4_cur: " aria-current=\"page\""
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

A broken document is not an error. If Smalt could read your request, the check succeeds with `200` and reports faults in the body. Errors are for requests Smalt could not run.

<h2 id="object">The error object</h2>

```json
{
  "error": {
    "type": "invalid_request",
    "code": "document_missing",
    "message": "The request body has no document field.",
    "doc_url": "https://example.com/errors/#document_missing"
  }
}
```

Branch on `type` and `code`; they are stable within an API version. The `message` is for people and may be reworded.

<h2 id="status">Status codes</h2>

| Status | Type | When |
| :--- | :--- | :--- |
| `400` | `invalid_request` | A field is missing, has the wrong type, or the JSON does not parse |
| `401` | `authentication` | The key is missing, unknown or revoked |
| `403` | `permission` | The key cannot reach this resource |
| `404` | `not_found` | No check has this id, or it has expired |
| `409` | `idempotency` | An Idempotency-Key was reused with a different body |
| `413` | `too_large` | The document is over 1 MB |
| `429` | `rate_limit` | Too many requests; wait for the time in `Retry-After` |
| `500`, `503` | `api` | Something failed on Smalt's side; retry with backoff |

<h2 id="retries">Retry safely</h2>

Send an `Idempotency-Key` with every `POST`. If a network error hides the response, repeat the request with the same key: Smalt returns the first result instead of running a second check. Keys are kept for 24 hours.

```bash
curl https://api.example.com/v1/checks \
  -H "Authorization: Bearer $SMALT_API_KEY" \
  -H "Idempotency-Key: 5d0c2b1e-check-note-42" \
  -d '{"document": "<note/>"}'
```

Retry `429`, `500` and `503` with exponential backoff. Do not retry other `4xx` responses: the same request will fail the same way.

<h2 id="limits">Rate limits</h2>

| Key | Requests per second | Burst |
| :--- | :--- | :--- |
| Test | 10 | 20 |
| Live | 100 | 200 |

These are the sample's numbers; a real service publishes its own. Every response carries the current budget, in the headers of the IETF `RateLimit` draft:

```http
RateLimit-Limit: 100
RateLimit-Remaining: 37
RateLimit-Reset: 2
```

When `RateLimit-Remaining` reaches zero, the next request gets `429` with `Retry-After` in seconds. The Python SDK waits and retries for you, up to three times.
