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
screenshot_alt: "The Docs theme: a calm white home page with an install command and topic tiles, and pages with a topic navigator, a reading column and On this page."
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
cur_quickstart: ""
cur_config: ""
cur_auth: ""
cur_search: ""
cur_a11y: ""
cur_api: ""
cur_sdks: " aria-current=\"page\""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "SDKs and libraries for JavaScript and Python | Docs"
description: "Use the sample docs-client libraries for JavaScript and Python: install, create a client, call each method, handle retries and errors."
keywords: "sdk documentation, client library docs, javascript python sdk"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "sdks"
headline: "SDKs and libraries"
lead: "Typed clients for JavaScript and Python that wrap every endpoint, retry what is safe to retry and raise clear errors."
crumb: "JavaScript and Python"
group_label: "Reference"
toc_1: "Install"
toc_1_id: "install"
toc_2: "Create a client"
toc_2_id: "create-a-client"
toc_3: "Methods"
toc_3_id: "methods"
toc_4: "Retries and errors"
toc_4_id: "retries-and-errors"
toc_5: "Versioning"
toc_5_id: "versioning"
prev_href: "/docs/api/"
prev_label: "Endpoints"
next_href: "/docs/reference/"
next_label: "Front-matter keys"
md_url: "/docs/sdks.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/sdks.md"
crumb_parent: "Reference"
crumb_parent_href: "/docs/api/"
related_1_href: "/docs/api/"
related_1_label: "Endpoints"
related_2_href: "/docs/quickstart/"
related_2_label: "API quickstart"
related_3_href: "/docs/reference/"
related_3_label: "Front-matter keys"
---

<div class="callout callout-sample" role="note">
<p><strong class="callout-h">Sample product</strong> The <code>docs-client</code> libraries are fictional. This page shows how library documentation reads in this theme.</p>
</div>

## Install

<div class="tabs" data-tabs>
<div class="tab-panel">
<p class="tab-label">JavaScript</p>

```bash
npm install docs-client
```

</div>
<div class="tab-panel">
<p class="tab-label">Python</p>

```bash
pip install docs-client
```

</div>
</div>

| Library | Runtime | Licence |
| --- | --- | --- |
| `docs-client` for JavaScript | Node.js 20 or newer, and current browsers | MIT |
| `docs-client` for Python | Python 3.10 or newer | MIT |

## Create a client

Pass the key once; every call made through the client sends it.

```js
import { Docs } from "docs-client";

const docs = new Docs(process.env.DOCS_API_KEY, { maxRetries: 2 });
```

## Methods

Each method maps to one endpoint in the [API reference](/docs/api/) and returns the same JSON, typed.

| Method | Endpoint | Returns |
| --- | --- | --- |
| `pages.list(params)` | `GET /v1/pages` | A list of pages |
| `pages.retrieve(slug)` | `GET /v1/pages/{slug}` | One page |
| `pages.publish(slug, body)` | `PUT /v1/pages/{slug}` | The published page |
| `pages.delete(slug)` | `DELETE /v1/pages/{slug}` | A deletion receipt |
| `search(q, params)` | `GET /v1/search` | Ranked sections |

## Retries and errors

The clients retry a request that failed with `429` or a `5xx` status up to `maxRetries` times, waiting for `Retry-After` when the API sends it. Any other failure raises an error carrying the API's `type`, `code` and `message`:

```python
from docs_client import Docs, AuthenticationError

try:
    docs.pages.retrieve("quickstart")
except AuthenticationError as err:
    print(err.code)  # "key_revoked"
```

## Versioning

The libraries follow semantic versioning. A minor version adds methods; only a major version removes or renames one, and the [changelog](/docs/changelog/) lists each change.
