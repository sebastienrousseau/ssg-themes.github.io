---
title: "Quickstart: send a first check to the API | Smalt"
description: "Create a test key, install the Python SDK or use cURL, send a first document to the Smalt API and read the faults it returns."
keywords: "smalt quickstart, api key, first request, python sdk"
layout: "doc"
language: "en"
translation_key: "getting-started"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Get started"
headline: "Quickstart"
lead: "Create a key, send one document and read the report. About five minutes."
prev_href: "/"
prev_label: "Home"
next_href: "/guides/"
next_label: "Guides"
toc_1: "Create a key"
toc_1_id: "key"
toc_2: "Install the SDK"
toc_2_id: "install"
toc_3: "Send a check"
toc_3_id: "first"
toc_4: "Read the response"
toc_4_id: "response"
toc_5: "Next steps"
toc_5_id: "next"
crumb_ld: "true"
crumb_home_path: ""
edit_url: "https://example.com/source/edit/main/docs/getting-started.md"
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
nav_1_cur: " aria-current=\"page\""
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
nav_5_cur: ""
nav_cta_label: "Get an API key"
nav_cta_url: "/getting-started/#key"
side_1_label: "Quickstart"
side_1_url: "/getting-started/"
side_1_cur: " aria-current=\"page\""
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

<h2 id="key">Create a key</h2>

Open **API keys** in your Smalt account and create a test key. Test keys start with `smalt_test_`, run every check a live key runs, and are never billed. Keep the key in an environment variable rather than in code:

```bash
export SMALT_API_KEY="smalt_test_your_key_here"
```

The key above is a placeholder; Smalt is a sample API and no key on this site works anywhere.

<h2 id="install">Install the SDK</h2>

The Python SDK wraps every endpoint and reads `SMALT_API_KEY` for you. It needs Python 3.10 or later.

```bash
pip install smalt
```

You can skip it: every endpoint is plain HTTPS with JSON bodies, so cURL or any HTTP client works the same way.

<h2 id="first">Send a check</h2>

Send a document with one mistake in it. Here `<to>` is never closed:

```bash
curl https://api.example.com/v1/checks \
  -H "Authorization: Bearer $SMALT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"document": "<note><to>Ada</note>"}'
```

The same request with the SDK:

```python
import smalt

client = smalt.Client()
check = client.checks.create(document="<note><to>Ada</note>")
print(check.ok)
```

<h2 id="response">Read the response</h2>

A check that runs returns `200 OK`, even when the document is broken. The `ok` field says whether it is well-formed, and `faults` says why not:

```json
{
  "id": "chk_7Qm2vX",
  "object": "check",
  "ok": false,
  "faults": [
    {
      "code": "mismatch",
      "line": 1,
      "column": 14,
      "message": "</note> does not close <to>"
    }
  ]
}
```

The fault sits at column 14, where `</note>` arrives while `<to>` is still open. Paste the same document into the [playground](/playground/) to see the same code and position without sending a request.

<h2 id="next">Next steps</h2>

- [Authenticate](/authentication/) with live keys and rotate them safely.
- [Handle errors and rate limits](/errors/) before you send real traffic.
- Browse every endpoint in the [API reference](/reference/).
