# Configuration

Quillstack reads its settings from `config.toml`. Every setting can also be set with an environment variable that starts with `QUILL_`. Environment variables take priority over the config file.

| Setting | Env variable | Default |
|---|---|---|
| `http.port` | `QUILL_HTTP_PORT` | 8740 |
| `storage.driver` | `QUILL_STORAGE_DRIVER` | `sqlite` |
| `storage.dsn` | `QUILL_STORAGE_DSN` | `/var/lib/quillstack/quill.db` |
| `log.level` | `QUILL_LOG_LEVEL` | `info` |
| `indexer.interval` | `QUILL_INDEXER_INTERVAL` | `30s` |

To switch to PostgreSQL, set `storage.driver` to `postgres` and put a PostgreSQL connection string in `storage.dsn`. PostgreSQL 14 or newer is required.

Changes to `config.toml` need a restart, except `log.level`, which is reloaded when the process receives a `SIGHUP` signal.
