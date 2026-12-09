---
title: "Your library: ISO 20022 camt.053 statements in Python"
description: "Parse ISO 20022 camt.053, camt.052 and camt.054 bank statements, find entries by return reason code, and generate validated reversing entries."
keywords: "bank statement parser, camt.053, camt.052, camt.054, ISO 20022, reversing entry, Python"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "index"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/statement/"
permalink: "https://example.com/"
name: "Your library"
short_name: "Your library"
schema: "page"
changefreq: "weekly"
news_publication_date: "2026-12-08"
eyebrow: "ISO 20022 bank statements"
headline: "Your library: ISO 20022 camt.053 statements in Python"
subtitle: "Read camt.053 statements and reverse returned entries."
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
hero_eyebrow: "ISO 20022 bank statements in Python"
hero_title: "Read camt.053 statements."
hero_title_muted: "Reverse returned entries."
hero_lead: "Your library parses ISO 20022 camt.053, camt.052 and camt.054 files, finds the entries returned with a given reason code such as AC04, and generates the reversing entry, validated against the ISO 20022 schema."
install_command: "python -m pip install yourlib"
spec_line: "Python · Library · CLI · REST API · MIT"
dev_eyebrow: "From the command line"
dev_title: "Find the return."
dev_title_muted: "Generate its reversal."
dev_lead: 'The CLI and the Python API call the same <code>yourlib.services</code> facade. <code>parse</code>, <code>entries</code>, <code>reverse</code> and <code>validate</code> also read from stdin with <code>-i -</code>.'
cmd1_name: "entries"
cmd1_label: "# The entries returned AC04 (closed account)"
cmd1: '<span class="syn-variable">yourlib</span> entries -i statement.xml -r <span class="syn-string">AC04</span>'
cmd2_name: "reverse"
cmd2_label: "# The reversing entry for them"
cmd2: '<span class="syn-variable">yourlib</span> reverse -i statement.xml -r <span class="syn-string">AC04</span> -o reversal.xml'
cmd3_name: "validate"
cmd3_label: "# Checked against the ISO 20022 XSD"
cmd3: '<span class="syn-variable">yourlib</span> validate -i reversal.xml'
cap_eyebrow: "What it does"
cap_title: "Parse, filter, reverse, validate."
cap1_eyebrow: "Parse"
cap1_title: "Every camt.05x message"
cap1_body: 'camt.052, camt.053 and camt.054 read into a typed, JSON-serialisable model. Parsing is namespace-agnostic, so each message version reads the same way.'
cap2_eyebrow: "Filter"
cap2_title: "By reason, status, date and amount"
cap2_body: 'Select booked entries by ISO return reason code (AC04, AC06, MD07 and others), status, booking-date range and amount range, then export them as CSV or JSON.'
cap3_eyebrow: "Reverse"
cap3_title: "One call, validated output"
cap3_body: 'A camt.053 reversing entry with the credit/debit indicator flipped, <code>RvslInd</code> set and the return reason carried. A reversal that does not validate is never returned.'
cap4_eyebrow: "Validate"
cap4_title: "Against the ISO 20022 XSDs"
cap4_body: 'Inbound and generated documents are checked against the ISO 20022 schemas bundled with the package, detected from the document&rsquo;s namespace.'
cap5_eyebrow: "Identifiers"
cap5_title: "IBAN, BIC and currency checks"
cap5_body: 'Account and party identifiers are validated with their ISO check rules, and amounts are read with the minor units of their ISO 4217 currency.'
cap6_eyebrow: "Untrusted input"
cap6_title: "Safe by default"
cap6_body: 'XML is parsed with entity expansion off; a pre-flight guard caps the size and refuses inline DOCTYPE and ENTITY declarations; output paths are traversal-checked.'
suite_title: "Three packages."
suite_title_muted: "One version."
suite_lead: 'Every member calls the core&rsquo;s <code>yourlib.services</code> facade and ships the core&rsquo;s version number.'
suite1_eyebrow: "Core"
suite1_name: "yourlib"
suite1_body: "The library, the CLI and the REST API."
suite1_url: "https://example.com/packages/yourlib/"
suite1_link: "yourlib in the package index"
suite2_eyebrow: "AI agents"
suite2_name: "yourlib-mcp"
suite2_body: "A Model Context Protocol server exposing the library as agent tools."
suite2_url: "https://example.com/source-mcp"
suite2_link: "yourlib-mcp source"
suite3_eyebrow: "Editors"
suite3_name: "yourlib-lsp"
suite3_body: "A Language Server Protocol server for reversing-entry data files."
suite3_url: "https://example.com/source-lsp"
suite3_link: "yourlib-lsp source"
suite_cta: "Every package in the suite"
---
Your library is a sample open-source Python library, CLI and REST API
for ISO 20022 Bank-to-Customer cash management messages. It reads the
statements a bank sends (camt.053), the intraday reports (camt.052) and
the debit and credit notifications (camt.054), and it turns a returned
payment into the reversing entry your books need.

This is sample copy for the Statement theme. Replace it, and the home page
keys in this page's front matter, with your own product's words.
