# Rate limits

Each API token can make 600 requests per minute. The search endpoint has a separate, lower limit of 60 requests per minute per token.

When you go over a limit, the API answers with HTTP 429 and a `Retry-After` header that says how many seconds to wait.

Every response includes these headers:

- `X-RateLimit-Limit` – the limit for this endpoint
- `X-RateLimit-Remaining` – requests left in the current window
- `X-RateLimit-Reset` – Unix time when the window resets

Self-hosted admins can change the limits with `ratelimit.per_minute` and `ratelimit.search_per_minute`.
