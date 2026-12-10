# Notes API

## Create a note

`POST /v1/notes` with a JSON body:

```json
{"title": "Meeting notes", "body": "…", "folder_id": "fld_123", "tags": ["work"]}
```

Only `title` is required. A title can be at most 200 characters and a body at most 1 MB. The response is HTTP 201 with the new note, whose id starts with `note_`.

## List notes

`GET /v1/notes` returns notes newest first. Use `limit` (default 25, maximum 100) and the `cursor` value from the previous response to page through results.

## Update and delete

`PATCH /v1/notes/{id}` updates only the fields you send. `DELETE /v1/notes/{id}` moves the note to the trash. Notes stay in the trash for 30 days, then they are deleted forever. `POST /v1/notes/{id}/restore` brings a note back from the trash.
