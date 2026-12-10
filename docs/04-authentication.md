# Authentication

Every API request must send an API token in the `Authorization` header:

```
Authorization: Bearer qs_live_xxxxxxxx
```

Tokens start with `qs_live_` for production and `qs_test_` for test workspaces. Create a token in the web UI under **Settings → API tokens**, or with `quillstackd token create --name ci-bot`.

Tokens expire after 90 days by default. An admin can change this with the `auth.token_ttl` setting, up to a maximum of 365 days. A request with an expired or missing token gets HTTP 401.

Token scopes:

- `notes:read` – read notes, folders and tags
- `notes:write` – create, update and delete notes
- `admin` – manage users and tokens

A token without the right scope gets HTTP 403.
