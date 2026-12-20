# Make your first API request

> Get a test key, send one request and read the response in under five minutes.

**Sample product:** The Docs API on this page is fictional. It shows how a quickstart reads in this theme; no request here reaches a real service.

## Get a test key

Every request carries a secret key. Test keys start with `dk_test_` and only touch test data, so you can try every endpoint without publishing anything. Keep the key in an environment variable rather than in code:

```bash
export DOCS_API_KEY="dk_test_51Hc8sample"
```

## Make your first request

List the pages in your documentation. The API answers in JSON over HTTPS at `https://api.example.com/v1`:

**cURL**

```bash
curl https://api.example.com/v1/pages?limit=2 \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**JavaScript**

```js
import { Docs } from "docs-client";

const docs = new Docs(process.env.DOCS_API_KEY);
const pages = await docs.pages.list({ limit: 2 });
```

**Python**

```python
from docs_client import Docs

docs = Docs(os.environ["DOCS_API_KEY"])
pages = docs.pages.list(limit=2)
```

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
