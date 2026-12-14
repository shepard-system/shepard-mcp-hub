# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [SemVer](https://semver.org/).

## [0.1.0] - 2026-12-14

First release.

### Added

- The hub mounts every server package found through the `shepard.servers` entry point group, under
  its entry point name.
- stdio by default; HTTP with `FASTMCP_TRANSPORT=http` and a required bearer token
  (`SHEPARD_HUB_TOKEN`).
- `Dockerfile` for the HTTP hub with the
  [mailbox](https://github.com/shepard-system/shepard-mcp-hub-mailbox) server.
- Servers install as optional extras (`uv sync --extra mailbox`).
- `add-server` skill with a demo server template for agents that write new servers.
