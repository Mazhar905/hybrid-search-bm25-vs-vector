# Troubleshooting

**`address already in use` on start.** Another process is using port 8740. Stop it, or set `QUILL_HTTP_PORT` to a free port.

**`database is locked`.** Two Quillstack processes are using the same SQLite file. Only one process may open a SQLite database. For more than one node, switch to PostgreSQL.

**New notes are missing from search.** Wait up to 30 seconds for the indexer. If notes are still missing, run `quillstackd reindex` to rebuild the whole index.

**401 Unauthorized.** The token is missing, wrong, or expired. Tokens expire after 90 days unless the admin changed `auth.token_ttl`.

**Webhooks stopped.** A webhook is disabled after 50 failed deliveries in a row. Fix your endpoint, then turn the webhook back on in **Settings → Webhooks**.

To get more detail, set `log.level` to `debug` and send the process a `SIGHUP`.
