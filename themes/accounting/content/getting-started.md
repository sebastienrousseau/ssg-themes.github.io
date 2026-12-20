---
title: "Get started: install and parse camt.053 | Accounting"
description: "Install the package, parse a camt.053 statement, select the AC04 returns and generate the validated reversing entry in Python or the CLI."
keywords: "install, quickstart, parse camt.053 python, generate reversing entry"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/accounting/getting-started/"
permalink: "https://example.com/getting-started/"
name: "Accounting"
short_name: "Accounting"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Get started"
headline: "Get started with Accounting"
subtitle: "Install the package, parse a statement, generate a reversal."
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
## Install

This sample assumes Python 3.11 or newer and no system libraries.

```sh
python -m pip install yourlib
```

Two optional extras:

```sh
python -m pip install "yourlib[api]"    # the REST API server
python -m pip install "yourlib[fast]"   # a faster XSD validator
```

The base install parses, validates and generates without the web stack.

## Parse a statement and reverse a return

```python
from yourlib import parse_statement, services

# statement_xml holds an incoming camt.053 document.
statement = parse_statement(statement_xml)
print(statement.account.identifier())
print(len(statement.entries))

# The entries returned AC04 (closed account).
ac04 = statement.entries_with_reason("AC04")

# The validated reversing entry: the original CRDT becomes DBIT.
reversal_xml = services.generate_reversal(statement_xml, reason_code="AC04")
```

## The same from the command line

```sh
yourlib entries -i statement.xml -r AC04                  # the AC04 entries
yourlib reverse -i statement.xml -r AC04 -o reversal.xml  # the reversing entry
yourlib validate -i reversal.xml                          # against the ISO XSD
```

`parse`, `entries`, `reverse` and `validate` accept `-i -` to read from
stdin.

## Next steps

- The [features](/features/) page lists what the library does.
- [What is camt.053?](/camt-053/) explains the statement messages.
- The [documentation](/documentation/) holds the user manual and the API
  reference.
