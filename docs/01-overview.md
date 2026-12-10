# Overview

Quillstack is a fictional, self-hosted notes API used as the sample corpus for this project. It stores notes, folders and tags, and exposes them over a REST API.

Quillstack is written in Go and ships as a single binary called `quillstackd`. The current stable release is version 3.2. Version 3.0 removed the legacy XML export and replaced it with JSON Lines export.

Main components:

- **API server**: serves the REST API on port 8740 by default.
- **Indexer**: a background worker that builds the full-text search index every 30 seconds.
- **Storage**: SQLite for single-node installs, PostgreSQL for clustered installs.

Quillstack is released under the Apache 2.0 license.
