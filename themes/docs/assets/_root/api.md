# API reference

> Five endpoints for pages and search, each with its parameters beside the request and the response.

**Sample product:** The Docs API is fictional and no request on this page reaches a real service. The layout is what your own reference gets: each endpoint's parameters beside its request and response.

All endpoints live under `https://api.example.com/v1`, take and return JSON, and need a [bearer key](/docs/authentication/).

- [GET `/v1/pages`](#list-pages)
- [GET `/v1/pages/{slug}`](#retrieve-a-page)
- [PUT `/v1/pages/{slug}`](#publish-a-page)
- [DELETE `/v1/pages/{slug}`](#delete-a-page)
- [GET `/v1/search`](#search-sections)

## List pages

GET `/v1/pages`

Returns pages newest first, one page of results at a time.

### Query parameters

- `locale` (string): Only pages in this language, such as `en` or `fr`.
- `limit` (integer): How many pages to return, from 1 to 100. Defaults to 20.
- `starting_after` (string): A page slug; results start after it. Use the last slug of the previous list.

**Request**

```bash
curl "https://api.example.com/v1/pages?locale=en&limit=2" \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Response**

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

## Retrieve a page

GET `/v1/pages/{slug}`

Returns one page with its body as Markdown or HTML.

### Parameters

- `slug` (string) (required): The page's slug, in the path.
- `format` (string): `markdown` or `html`. Defaults to `markdown`.

**Request**

```bash
curl https://api.example.com/v1/pages/quickstart \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Response**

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

## Publish a page

PUT `/v1/pages/{slug}`

Creates the page or replaces it. Sending the same body twice changes nothing, so a retry is always safe.

### Body parameters

- `title` (string) (required): The page title, up to 120 characters.
- `markdown` (string) (required): The page body, up to 1 MB.
- `locale` (string): The page's language. Defaults to the project's default locale.

**Request**

```bash
curl -X PUT https://api.example.com/v1/pages/quickstart \
  -H "Authorization: Bearer $DOCS_API_KEY" \
  -d '{"title": "API quickstart", "markdown": "## Get a test key"}'
```

**Response**

```json
{
  "object": "page",
  "slug": "quickstart",
  "status": "published",
  "updated": "2026-12-20T09:20:41Z"
}
```

## Delete a page

DELETE `/v1/pages/{slug}`

Deletes the page in every language. This cannot be undone; the slug is free to reuse at once.

### Parameters

- `slug` (string) (required): The page to delete, in the path.

**Request**

```bash
curl -X DELETE https://api.example.com/v1/pages/old-guide \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Response**

```json
{ "object": "page", "slug": "old-guide", "deleted": true }
```

## Search sections

GET `/v1/search`

Ranks heading sections against a question in plain words, the same way the search field on this site does.

### Query parameters

- `q` (string) (required): The question or keywords, up to 200 characters.
- `locale` (string): Search one language only.
- `limit` (integer): From 1 to 20. Defaults to 5.

**Request**

```bash
curl "https://api.example.com/v1/search?q=rotate+a+key" \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Response**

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
