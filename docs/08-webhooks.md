# Webhooks

Webhooks send an HTTP POST to your URL when something happens. Supported events are `note.created`, `note.updated`, `note.deleted` and `note.restored`.

Each webhook request has an `X-Quill-Signature` header. It is an HMAC-SHA256 of the raw request body, made with the webhook's signing secret. Always check the signature before you trust the payload.

Your endpoint must answer with a 2xx status within 10 seconds. If it does not, Quillstack retries up to 5 times with exponential backoff: after 1, 2, 4, 8 and 16 minutes. After the fifth failed retry, the delivery is marked as failed and shown in **Settings → Webhooks → Deliveries**.

A webhook that fails 50 deliveries in a row is disabled automatically.
