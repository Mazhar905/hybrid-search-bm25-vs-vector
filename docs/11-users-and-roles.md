# Users and roles

Quillstack has three roles:

- **Owner** – full control, including billing and deleting the workspace. Each workspace has exactly one owner.
- **Admin** – manages users, tokens, webhooks and settings, but cannot delete the workspace.
- **Member** – creates and edits their own notes and notes shared with them.

Invite a user with `quillstackd user invite --email <address> --role member`. Invites expire after 7 days.

Ownership can be moved to another admin with `quillstackd workspace transfer --to <user>`. The old owner becomes an admin.
