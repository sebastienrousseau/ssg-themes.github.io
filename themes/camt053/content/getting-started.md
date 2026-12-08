---
title: "Get started with camt053 | camt053"
description: "Install camt053 from PyPI, parse a camt.053 statement, select the AC04 returns and generate the validated reversing entry in Python or the CLI."
keywords: "install camt053, camt053 quickstart, parse camt.053 python, generate reversing entry"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/camt053/getting-started/"
permalink: "https://example.com/camt053/getting-started/"
name: "camt053"
short_name: "camt053"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Get started"
headline: "Get started with camt053"
subtitle: "Install the package, parse a statement, generate a reversal."
last_reviewed: "2026-12-08"
banner_alt: "camt053 logo"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
## Install

camt053 needs Python 3.11 or newer. CI tests it on 3.11, 3.12, 3.13 and
3.14 on Linux, macOS and Windows. It needs no system libraries.

```sh
python -m pip install camt053
```

Three optional extras:

```sh
python -m pip install "camt053[api]"         # the REST API: FastAPI, uvicorn
python -m pip install "camt053[fast]"        # lxml for faster XSD validation
python -m pip install "camt053[telemetry]"   # OpenTelemetry API for spans and metrics
```

The base install parses, validates and generates without the web stack.
`fast` only changes speed: a document `lxml` accepts is one the pure-Python
validator accepts too.

## Parse a statement and reverse a return

```python
from camt053 import parse_statement, services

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
camt053 entries -i statement.xml -r AC04                  # the AC04 entries
camt053 reverse -i statement.xml -r AC04 -o reversal.xml  # the reversing entry
camt053 validate -i reversal.xml                          # against the ISO XSD
```

`parse`, `entries`, `reverse` and `validate` accept `-i -` to read from
stdin. The other commands are `reasons`, `classify`, `message-types`,
`validate-id` and `check-cbpr-readiness`.

## Next steps

- The [10-minute quickstart](https://github.com/sebastienrousseau/camt053/blob/main/docs/quickstart.md)
  walks install, validate, parse and reverse with real commands and output.
- Twenty-seven runnable [examples](https://github.com/sebastienrousseau/camt053/tree/main/examples)
  are executed in CI.
- The [documentation](/documentation/) holds the user manual and the API
  reference.
