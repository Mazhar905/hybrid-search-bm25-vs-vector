# Installation

## System requirements

Quillstack needs at least 2 CPU cores and 1 GB of RAM. For more than 50,000 notes, 4 GB of RAM is recommended. Supported operating systems are Linux (x86_64 and arm64) and macOS 13 or later. Windows is not supported; use WSL2 instead.

## Install with Docker

```bash
docker run -d -p 8740:8740 -v quill-data:/var/lib/quillstack quillstack/quillstackd:3.2
```

Data is stored in `/var/lib/quillstack` inside the container. Always mount a volume there, or your notes are lost when the container is removed.

## Install the binary

Download `quillstackd` for your platform, make it executable, and run `quillstackd init` once. The `init` command creates the config file at `~/.config/quillstack/config.toml` and an admin user. The first admin password is printed only once in the terminal.
