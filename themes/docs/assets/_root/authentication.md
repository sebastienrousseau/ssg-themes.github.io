# Authenticate requests

> Send a bearer key with every request, keep test and live keys apart, and rotate keys without downtime.

**Sample product:** The Docs API and its keys are fictional. This guide shows how an authentication page reads in this theme.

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
