---
title: "Security: untrusted XML and signed releases | Your library"
description: "How Your library handles untrusted bank XML, how its releases are built, and how to report a vulnerability in it."
keywords: "security, untrusted XML, XXE, signed releases, SBOM, vulnerability report"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/statement/security/"
permalink: "https://example.com/security/"
name: "Your library"
short_name: "Your library"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Security"
headline: "Security: untrusted XML and signed releases"
subtitle: "Untrusted XML in, signed and attested releases out."
last_reviewed: "2026-12-08"
banner_alt: "Printed charts, a pen and a tablet on a meeting-room table"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
brand_name: "Your library"
site_origin: "https://example.com"
social_image: "https://cloudcdn.pro/stocks/images/corporate-finance-1200.webp"
social_image_alt: "Printed charts, a pen and a tablet on a meeting-room table"
publisher_type: "Organization"
publisher_name: "Example Co"
publisher_url: "https://example.com/"
app_id: "app"
app_description: "A sample library, CLI and REST API that read ISO 20022 camt.052, camt.053 and camt.054 bank statements, find entries by return reason code and generate reversing entries validated against the ISO 20022 XSD."
app_language: "Python"
app_license: '["https://opensource.org/licenses/MIT"]'
repo_url: "https://example.com/source"
repo_label: "Source"
package_url: "https://example.com/packages/yourlib/"
package_label: "Package index"
footer_status: "Open source · MIT"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "Example Co"
licence_note: "Sample content under the MIT licence."
bookmark_key: "statement:bookmarks"
---
## Untrusted input

Your library is the entry point for untrusted XML from banks. Parsing
neutralises XXE and billion-laughs attacks. A pre-flight guard enforces a
byte cap and refuses inline DOCTYPE and ENTITY declarations, the REST API
caps request bodies, and output paths are traversal-checked.

## Releases

Describe here how releases are built and signed: for example, from a
signed tag in CI, with build provenance and a software bill of materials
(SBOM) published next to each release.

## Testing

Describe here how the parser is tested: unit tests, fuzzing of the XML
entry points, and type checking.

## Reporting a vulnerability

Report a vulnerability privately to
[security@example.com](mailto:security@example.com). The
[security.txt](/.well-known/security.txt) file carries the same contact.
