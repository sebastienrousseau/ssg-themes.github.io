---
language: "en"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/docs/"
base_path: "/docs/"
home_rel: ""
en_current: " aria-current=\"true\""
fr_current: ""
name: "Docs"
short_name: "Docs"
version_label: "v0.1.0"
author: "SSG Theme Suite"
label_version: "Release notes for version 0.1.0"
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_docs: "Documentation"
label_docs_nav: "Documentation sections"
label_footer_nav: "Documentation"
label_project: "Project"
label_crumbs: "Breadcrumb"
label_pager: "Previous and next page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_updated: "Updated"
label_edit: "Edit this page on GitHub"
label_report: "Report a problem"
label_licence: "Licence"
label_security: "Security"
label_copy: "Copy"
label_copied: "Copied"
label_copy_page: "Copy page"
label_copy_page_title: "Copy this page as Markdown"
label_view_md: "View as Markdown"
label_related: "Related pages"
label_ask: "Ask the docs"
label_search: "Search the documentation"
search_placeholder: "Search or ask"
find_results: "Sections"
find_answer: "Answer from the docs"
find_answer_note: "Quoted from these pages, not generated. Nothing leaves your browser."
find_sources: "Sources"
find_none: "No section matches. Try fewer or different words."
find_no_answer: "The docs do not answer this directly. The closest sections are below."
find_count: "{n} sections found"
find_hint: "Enter to open, Esc to close"
find_loading: "Loading the index"
nav_home: "Home"
nav_start: "Get started"
nav_guides: "Guides"
nav_concepts: "Concepts"
nav_ref: "Reference"
nav_changes: "Changelog"
grp_start: "Get started"
grp_guides: "Guides"
grp_concepts: "Concepts"
grp_api: "API reference"
grp_sdks: "SDKs and libraries"
grp_apps: "Apps"
grp_ref: "Reference"
grp_changes: "Changelog"
side_install: "Install the theme"
side_quickstart: "API quickstart"
side_config: "Configure the theme"
side_auth: "Authenticate requests"
side_search: "Search and answers"
side_a11y: "Accessibility"
side_api: "Endpoints"
side_sdks: "JavaScript and Python"
side_apps: "Desktop and command line"
side_ref: "Front-matter keys"
side_changes: "Release notes"
footer_note: "Docs is the sample brand of this theme. The API, libraries and apps it documents are fictional; the theme pages describe the real theme."
copyright: "© 2026 SSG Theme Suite. Licensed under MIT or Apache-2.0."
screenshot_alt: "The Docs theme: a navy home banner with a request console, entry cards for each kind of documentation, and pages with side navigation, contents and search."
issues_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/issues"
licence_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/LICENSE-MIT"
security_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/SECURITY.md"
date: "2026-12-20"
date_label: "20 December 2026"
label_made_with: "Made with Static Site Generator"
slug_made_with: "made-with-static-site-generator/"
sample_badge: "Sample product"
slug_install: "installation"
slug_quickstart: "quickstart"
slug_config: "configuration"
slug_auth: "authentication"
slug_search: "search"
slug_a11y: "accessibility"
slug_api: "api"
slug_sdks: "sdks"
slug_apps: "apps"
slug_ref: "reference"
slug_changes: "changelog"
cur_install: ""
cur_quickstart: " aria-current=\"page\""
cur_config: ""
cur_auth: ""
cur_search: ""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "API quickstart: your first request | Docs"
description: "Make a first request to the sample Docs API in cURL, JavaScript or Python, then read the list response it returns. A quickstart layout example."
keywords: "api quickstart, first api request, docs template example"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "quickstart"
headline: "Make your first API request"
lead: "Get a test key, send one request and read the response in under five minutes."
crumb: "API quickstart"
crumb_parent: "Get started"
crumb_parent_href: "/docs/installation/"
group_label: "Get started"
page_badge: "Sample product"
toc_1: "Get a test key"
toc_1_id: "get-a-test-key"
toc_2: "Make your first request"
toc_2_id: "make-your-first-request"
toc_3: "Read the response"
toc_3_id: "read-the-response"
toc_4: "Next steps"
toc_4_id: "next-steps"
prev_href: "/docs/installation/"
prev_label: "Install the theme"
next_href: "/docs/configuration/"
next_label: "Configure the theme"
md_url: "/docs/quickstart.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/quickstart.md"
related_1_href: "/docs/authentication/"
related_1_label: "Authenticate requests"
related_2_href: "/docs/sdks/"
related_2_label: "JavaScript and Python"
related_3_href: "/docs/api/"
related_3_label: "Endpoints"
---

<div class="callout callout-sample" role="note">
<p><strong class="callout-h">Sample product</strong> The Docs API on this page is fictional. It shows how a quickstart reads in this theme; no request here reaches a real service.</p>
</div>

## Get a test key

Every request carries a secret key. Test keys start with `dk_test_` and only touch test data, so you can try every endpoint without publishing anything. Keep the key in an environment variable rather than in code:

```bash
export DOCS_API_KEY="dk_test_51Hc8sample"
```

## Make your first request

List the pages in your documentation. The API answers in JSON over HTTPS at `https://api.example.com/v1`:

<div class="tabs" data-tabs>
<div class="tab-panel">
<p class="tab-label">cURL</p>

```bash
curl https://api.example.com/v1/pages?limit=2 \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

</div>
<div class="tab-panel">
<p class="tab-label">JavaScript</p>

```js
import { Docs } from "docs-client";

const docs = new Docs(process.env.DOCS_API_KEY);
const pages = await docs.pages.list({ limit: 2 });
```

</div>
<div class="tab-panel">
<p class="tab-label">Python</p>

```python
from docs_client import Docs

docs = Docs(os.environ["DOCS_API_KEY"])
pages = docs.pages.list(limit=2)
```

</div>
</div>

## Read the response

A list always has the same shape: the items in `data`, and `has_more` when another page of results follows.

```json
{
  "object": "list",
  "data": [
    { "slug": "installation", "title": "Install the theme", "locale": "en" },
    { "slug": "quickstart", "title": "API quickstart", "locale": "en" }
  ],
  "has_more": true
}
```

## Next steps

- [Authenticate requests](/docs/authentication/) explains live keys, rotation and the errors a bad key returns.
- The [API reference](/docs/api/) lists every endpoint with its parameters, a request and the JSON it returns.
- The [JavaScript and Python libraries](/docs/sdks/) wrap the same calls with retries and typed responses.
