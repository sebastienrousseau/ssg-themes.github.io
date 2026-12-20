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
cur_quickstart: ""
cur_config: ""
cur_auth: " aria-current=\"page\""
cur_search: ""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "Authenticate API requests with keys | Docs"
description: "Authenticate requests to the sample Docs API: bearer keys, test and live prefixes, key rotation without downtime, error objects and rate limits."
keywords: "api authentication guide, bearer key, rotate api key"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "auth"
headline: "Authenticate requests"
lead: "Send a bearer key with every request, keep test and live keys apart, and rotate keys without downtime."
crumb: "Authenticate requests"
crumb_parent: "Guides"
crumb_parent_href: "/docs/configuration/"
group_label: "Guides"
page_badge: "Sample product"
toc_1: "Send the key"
toc_1_id: "send-the-key"
toc_2: "Test and live keys"
toc_2_id: "test-and-live-keys"
toc_3: "Rotate a key"
toc_3_id: "rotate-a-key"
toc_4: "Errors"
toc_4_id: "errors"
toc_5: "Rate limits"
toc_5_id: "rate-limits"
prev_href: "/docs/configuration/"
prev_label: "Configure the theme"
next_href: "/docs/search/"
next_label: "Search and answers"
md_url: "/docs/authentication.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/authentication.md"
related_1_href: "/docs/quickstart/"
related_1_label: "API quickstart"
related_2_href: "/docs/api/"
related_2_label: "Endpoints"
related_3_href: "/docs/sdks/"
related_3_label: "JavaScript and Python"
---

<div class="callout callout-sample" role="note">
<p><strong class="callout-h">Sample product</strong> The Docs API and its keys are fictional. This guide shows how an authentication page reads in this theme.</p>
</div>

## Send the key

Authenticate every request with a bearer key in the `Authorization` header. Requests without a key, or with a key in the query string, are refused.

```bash
curl https://api.example.com/v1/pages \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

## Test and live keys

| Prefix | Reaches | Use it for |
| --- | --- | --- |
| `dk_test_` | Test data only | Development, CI and trying the API |
| `dk_live_` | Your published documentation | Production publishing jobs |

A test key can never change a live page, so a mistake in a script cannot reach your readers.

## Rotate a key

Create the new key, deploy it, then revoke the old one. Both keys work during the overlap, so a rotation needs no downtime. Revoked keys stop working within one minute.

## Errors

A missing, malformed or revoked key returns `401` with an error object. A valid key without permission for the page returns `403`.

```json
{
  "error": {
    "type": "authentication_error",
    "code": "key_revoked",
    "message": "This API key was revoked. Create a new key and retry."
  }
}
```

## Rate limits

Each key may make 100 requests a minute. Every response carries `RateLimit-Remaining`; a request over the limit returns `429` with a `Retry-After` header in seconds.
