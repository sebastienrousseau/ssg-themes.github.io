# SDKs and libraries

> Typed clients for JavaScript and Python that wrap every endpoint, retry what is safe to retry and raise clear errors.

**Sample product:** The `docs-client` libraries are fictional. This page shows how library documentation reads in this theme.

## Install

**JavaScript**

```bash
npm install docs-client
```

**Python**

```bash
pip install docs-client
```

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
