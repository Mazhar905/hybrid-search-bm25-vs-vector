# Search

`GET /v1/search?q=...` runs a full-text search over note titles and bodies. Matches in the title are ranked higher than matches in the body.

The search index is built by the indexer every 30 seconds (see `indexer.interval`), so a new note can take up to 30 seconds to show up in search results.

Search supports:

- exact phrases in double quotes: `"quarterly review"`
- excluding words with a minus sign: `budget -draft`
- filtering by tag: `tag:work`
- filtering by folder: `folder:fld_123`

Search returns at most 50 results per request. Queries longer than 256 characters are rejected with HTTP 400.
