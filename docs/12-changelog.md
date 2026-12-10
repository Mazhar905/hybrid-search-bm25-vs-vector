# Changelog

## 3.2 (current)
- Added the `tag:` and `folder:` search filters.
- Search limit per token is now 60 requests per minute (was 30).

## 3.1
- Added `POST /v1/notes/{id}/restore`.
- Webhook retries now use exponential backoff.

## 3.0
- **Breaking:** removed the XML export. Use `quillstackd export --format jsonl`.
- **Breaking:** API tokens now start with `qs_live_` or `qs_test_`. Old tokens stopped working.
- PostgreSQL 14 is now the minimum version for clustered installs.
