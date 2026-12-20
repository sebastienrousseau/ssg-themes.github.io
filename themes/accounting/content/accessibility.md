---
title: "Accessibility statement | Accounting"
description: "How this site is built to be accessible: semantic markup, keyboard navigation, light and dark modes, and an automated audit on every build."
keywords: "accessibility, WCAG, keyboard navigation, dark mode"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/accounting/accessibility/"
permalink: "https://example.com/accessibility/"
name: "Accounting"
short_name: "Accounting"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Accessibility"
headline: "Accessibility of the Accounting website"
subtitle: "What the site does for accessibility, and how to report a problem."
last_reviewed: "2026-12-08"
banner_alt: "Printed charts, a pen and a tablet on a meeting-room table"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
brand_name: "Accounting"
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
## What the site does

This site uses semantic HTML with one heading per page and landmarks for
the header, navigation, main content and footer. A skip link leads to the
main content, the menu works from the keyboard, and the colour theme
follows the system setting, with a control to choose light or dark and
another to reduce motion.

## How it is checked

Every build runs the `ssg audit` gates, which include accessibility
checks, and the build fails on a finding. Text in the light and dark
colour modes, the camt.053 tables and code samples included, is checked
against the WCAG AAA contrast ratio.

## Reporting a problem

If something on the site does not work for you, write to
[hello@example.com](mailto:hello@example.com) and say which page and what
happened.
