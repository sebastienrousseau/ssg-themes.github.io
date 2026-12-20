---
title: "API reference: every endpoint of Smalt | Smalt"
description: "Every Smalt endpoint with its method, path, parameters, a request in cURL and the JSON it returns: create, retrieve, list and delete checks, list codes."
keywords: "smalt api reference, endpoints, parameters, json responses"
layout: "doc"
language: "en"
translation_key: "reference"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Reference"
headline: "API reference"
lead: "Five endpoints under https://api.example.com/v1, all JSON over HTTPS."
prev_href: "/formats/"
prev_label: "Concepts"
next_href: "/changelog/"
next_label: "Changelog"
crumb_ld: "true"
crumb_home_path: ""
edit_url: "https://example.com/source/edit/main/docs/reference.md"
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
nav_4_cur: " aria-current=\"page\""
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
side_4_cur: ""
side_5_label: "Playground"
side_5_url: "/playground/"
side_5_cur: ""
side_6_label: "Concepts"
side_6_url: "/formats/"
side_6_cur: ""
side_7_label: "API reference"
side_7_url: "/reference/"
side_7_cur: " aria-current=\"page\""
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

Authenticate every request with a [bearer key](/authentication/). Errors share [one shape](/errors/).

<ul class="endpoint-index">
<li><a href="#create-check"><span class="method method-post">POST</span> <code>/v1/checks</code></a></li>
<li><a href="#retrieve-check"><span class="method method-get">GET</span> <code>/v1/checks/{id}</code></a></li>
<li><a href="#list-checks"><span class="method method-get">GET</span> <code>/v1/checks</code></a></li>
<li><a href="#delete-check"><span class="method method-delete">DELETE</span> <code>/v1/checks/{id}</code></a></li>
<li><a href="#list-fault-codes"><span class="method method-get">GET</span> <code>/v1/fault-codes</code></a></li>
</ul>

<section class="endpoint" aria-labelledby="create-check">
<div class="endpoint-doc">

<h2 id="create-check">Create a check</h2>

<p class="endpoint-line"><span class="method method-post">POST</span> <code>/v1/checks</code></p>

Checks one document and stores the result. Returns `200` with the check, whether or not the document is well-formed.

<h3>Body parameters</h3>
<dl class="params">
<div><dt><code>document</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The markup to check, up to 1 MB.</dd></div>
<div><dt><code>format</code> <span class="param-type">string</span></dt><dd>One of <code>xml</code>, <code>feed</code> or <code>svg</code>. Defaults to <code>xml</code>.</dd></div>
<div><dt><code>max_depth</code> <span class="param-type">integer</span></dt><dd>Deepest element nesting allowed before the check stops. Defaults to 256.</dd></div>
<div><dt><code>metadata</code> <span class="param-type">object</span></dt><dd>Up to 20 string pairs stored with the check and returned with it.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl https://api.example.com/v1/checks \
  -H "Authorization: Bearer $SMALT_API_KEY" \
  -H "Idempotency-Key: 8f14e45f-note" \
  -d '{"document": "<note><to>Ada</to></note>"}'
```

<p class="code-cap">Response</p>

```json
{
  "id": "chk_9Lp4Rz",
  "object": "check",
  "ok": true,
  "format": "xml",
  "root": "note",
  "elements": 2,
  "faults": [],
  "created": "2026-12-20T09:14:03Z"
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="retrieve-check">
<div class="endpoint-doc">

<h2 id="retrieve-check">Retrieve a check</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/checks/{id}</code></p>

Returns a stored check. Test checks expire after 24 hours, live checks after 30 days.

<h3>Path parameters</h3>
<dl class="params">
<div><dt><code>id</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The id returned when the check was created.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl https://api.example.com/v1/checks/chk_7Qm2vX \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "id": "chk_7Qm2vX",
  "object": "check",
  "ok": false,
  "format": "xml",
  "faults": [
    {
      "code": "mismatch",
      "line": 1,
      "column": 14,
      "message": "</note> does not close <to>"
    }
  ],
  "created": "2026-12-20T09:12:41Z"
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="list-checks">
<div class="endpoint-doc">

<h2 id="list-checks">List checks</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/checks</code></p>

Returns checks newest first, one page at a time.

<h3>Query parameters</h3>
<dl class="params">
<div><dt><code>limit</code> <span class="param-type">integer</span></dt><dd>How many checks to return, from 1 to 100. Defaults to 20.</dd></div>
<div><dt><code>starting_after</code> <span class="param-type">string</span></dt><dd>A check id; the page starts after it. Use the last id of the previous page.</dd></div>
<div><dt><code>ok</code> <span class="param-type">boolean</span></dt><dd>Only well-formed (<code>true</code>) or faulty (<code>false</code>) checks.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl "https://api.example.com/v1/checks?limit=2&ok=false" \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "object": "list",
  "data": [
    { "id": "chk_7Qm2vX", "ok": false },
    { "id": "chk_3Hd8Kw", "ok": false }
  ],
  "has_more": true
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="delete-check">
<div class="endpoint-doc">

<h2 id="delete-check">Delete a check</h2>

<p class="endpoint-line"><span class="method method-delete">DELETE</span> <code>/v1/checks/{id}</code></p>

Deletes a stored check and the document it holds. This cannot be undone.

<h3>Path parameters</h3>
<dl class="params">
<div><dt><code>id</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The id of the check to delete.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl -X DELETE https://api.example.com/v1/checks/chk_7Qm2vX \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "id": "chk_7Qm2vX",
  "object": "check",
  "deleted": true
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="list-fault-codes">
<div class="endpoint-doc">

<h2 id="list-fault-codes">List fault codes</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/fault-codes</code></p>

Returns every fault code with a one-line description, so a client can show its own messages. Takes no parameters.



</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl https://api.example.com/v1/fault-codes \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "object": "list",
  "data": [
    { "code": "unclosed", "summary": "An element is never closed" },
    { "code": "mismatch", "summary": "A closing tag does not match" }
  ],
  "has_more": false
}
```

</div>
</section>
