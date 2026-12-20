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
cur_auth: ""
cur_search: ""
cur_a11y: ""
cur_api: " aria-current=\"page\""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "API reference: every endpoint | Docs"
description: "Every endpoint of the sample Docs API with its method, path and parameters beside a cURL request and the JSON it returns: pages and search."
keywords: "api reference layout, endpoints, request and response"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "api"
headline: "API reference"
lead: "Five endpoints for pages and search, each with its parameters beside the request and the response."
crumb: "Endpoints"
group_label: "API reference"
page_badge: "Sample product"
toc_1: "List pages"
toc_1_id: "list-pages"
toc_2: "Retrieve a page"
toc_2_id: "retrieve-a-page"
toc_3: "Publish a page"
toc_3_id: "publish-a-page"
toc_4: "Delete a page"
toc_4_id: "delete-a-page"
toc_5: "Search sections"
toc_5_id: "search-sections"
prev_href: "/docs/accessibility/"
prev_label: "Accessibility"
next_href: "/docs/sdks/"
next_label: "JavaScript and Python"
md_url: "/docs/api.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/api.md"
related_1_href: "/docs/sdks/"
related_1_label: "JavaScript and Python"
related_2_href: "/docs/quickstart/"
related_2_label: "API quickstart"
related_3_href: "/docs/reference/"
related_3_label: "Front-matter keys"
---

<div class="callout callout-sample" role="note">
<p><strong class="callout-h">Sample product</strong> The Docs API is fictional and no request on this page reaches a real service. The layout is what your own reference gets: each endpoint's parameters beside its request and response.</p>
</div>

All endpoints live under `https://api.example.com/v1`, take and return JSON, and need a [bearer key](/docs/authentication/).

<ul class="endpoint-index">
<li><a href="#list-pages"><span class="method method-get">GET</span> <code>/v1/pages</code></a></li>
<li><a href="#retrieve-a-page"><span class="method method-get">GET</span> <code>/v1/pages/{slug}</code></a></li>
<li><a href="#publish-a-page"><span class="method method-put">PUT</span> <code>/v1/pages/{slug}</code></a></li>
<li><a href="#delete-a-page"><span class="method method-delete">DELETE</span> <code>/v1/pages/{slug}</code></a></li>
<li><a href="#search-sections"><span class="method method-get">GET</span> <code>/v1/search</code></a></li>
</ul>

<section class="endpoint" aria-labelledby="list-pages">
<div class="endpoint-doc">

<h2 id="list-pages">List pages</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/pages</code></p>

Returns pages newest first, one page of results at a time.

<h3 id="list-pages-query">Query parameters</h3>
<dl class="params">
<div><dt><code>locale</code> <span class="param-type">string</span></dt><dd>Only pages in this language, such as <code>en</code> or <code>fr</code>.</dd></div>
<div><dt><code>limit</code> <span class="param-type">integer</span></dt><dd>How many pages to return, from 1 to 100. Defaults to 20.</dd></div>
<div><dt><code>starting_after</code> <span class="param-type">string</span></dt><dd>A page slug; results start after it. Use the last slug of the previous list.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl "https://api.example.com/v1/pages?locale=en&limit=2" \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "object": "list",
  "data": [
    { "slug": "installation", "title": "Install the theme" },
    { "slug": "quickstart", "title": "API quickstart" }
  ],
  "has_more": true
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="retrieve-a-page">
<div class="endpoint-doc">

<h2 id="retrieve-a-page">Retrieve a page</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/pages/{slug}</code></p>

Returns one page with its body as Markdown or HTML.

<h3 id="retrieve-a-page-params">Parameters</h3>
<dl class="params">
<div><dt><code>slug</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The page's slug, in the path.</dd></div>
<div><dt><code>format</code> <span class="param-type">string</span></dt><dd><code>markdown</code> or <code>html</code>. Defaults to <code>markdown</code>.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl https://api.example.com/v1/pages/quickstart \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "object": "page",
  "slug": "quickstart",
  "title": "API quickstart",
  "locale": "en",
  "updated": "2026-12-20T09:14:03Z",
  "markdown": "## Get a test key\n..."
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="publish-a-page">
<div class="endpoint-doc">

<h2 id="publish-a-page">Publish a page</h2>

<p class="endpoint-line"><span class="method method-put">PUT</span> <code>/v1/pages/{slug}</code></p>

Creates the page or replaces it. Sending the same body twice changes nothing, so a retry is always safe.

<h3 id="publish-a-page-body">Body parameters</h3>
<dl class="params">
<div><dt><code>title</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The page title, up to 120 characters.</dd></div>
<div><dt><code>markdown</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The page body, up to 1 MB.</dd></div>
<div><dt><code>locale</code> <span class="param-type">string</span></dt><dd>The page's language. Defaults to the project's default locale.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl -X PUT https://api.example.com/v1/pages/quickstart \
  -H "Authorization: Bearer $DOCS_API_KEY" \
  -d '{"title": "API quickstart", "markdown": "## Get a test key"}'
```

<p class="code-cap">Response</p>

```json
{
  "object": "page",
  "slug": "quickstart",
  "status": "published",
  "updated": "2026-12-20T09:20:41Z"
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="delete-a-page">
<div class="endpoint-doc">

<h2 id="delete-a-page">Delete a page</h2>

<p class="endpoint-line"><span class="method method-delete">DELETE</span> <code>/v1/pages/{slug}</code></p>

Deletes the page in every language. This cannot be undone; the slug is free to reuse at once.

<h3 id="delete-a-page-params">Parameters</h3>
<dl class="params">
<div><dt><code>slug</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The page to delete, in the path.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl -X DELETE https://api.example.com/v1/pages/old-guide \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

<p class="code-cap">Response</p>

```json
{ "object": "page", "slug": "old-guide", "deleted": true }
```

</div>
</section>

<section class="endpoint" aria-labelledby="search-sections">
<div class="endpoint-doc">

<h2 id="search-sections">Search sections</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/search</code></p>

Ranks heading sections against a question in plain words, the same way the search field on this site does.

<h3 id="search-sections-query">Query parameters</h3>
<dl class="params">
<div><dt><code>q</code> <span class="param-type">string</span> <span class="param-req">required</span></dt><dd>The question or keywords, up to 200 characters.</dd></div>
<div><dt><code>locale</code> <span class="param-type">string</span></dt><dd>Search one language only.</dd></div>
<div><dt><code>limit</code> <span class="param-type">integer</span></dt><dd>From 1 to 20. Defaults to 5.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Request</p>

```bash
curl "https://api.example.com/v1/search?q=rotate+a+key" \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

<p class="code-cap">Response</p>

```json
{
  "object": "list",
  "data": [
    {
      "slug": "authentication",
      "section": "rotate-a-key",
      "title": "Rotate a key",
      "score": 7.42
    }
  ],
  "has_more": false
}
```

</div>
</section>
