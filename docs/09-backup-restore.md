# Backup and restore

Run `quillstackd backup --out /backups/quill-2026-01-01.tar.gz` to create a backup. The backup holds the database, attachments and the config file, but not the search index, which is rebuilt on restore.

Backups can run while the server is running. For SQLite, Quillstack uses the SQLite online backup API, so writes are not blocked.

To restore, stop the server and run `quillstackd restore --in <file>`. Restoring replaces all current data. After a restore, the first start rebuilds the search index, which takes about 1 minute per 100,000 notes.

Export: `quillstackd export --format jsonl` writes every note as one JSON object per line. The old XML export was removed in version 3.0.
