---
name: add-server
description: Scaffold a new MCP server package for shepard-mcp-hub in its own repo
argument-hint: <server-id> [tool-names...]
disable-model-invocation: true
---

# Scaffold a New Server Package

A server is its own repo and package, `shepard-<id>`, next to the hub. The hub finds it through
the `shepard.servers` entry point. Nothing in the hub changes.

## Input

- `$ARGUMENTS[0]` — server id, lowercase (e.g. `notion`). It becomes the namespace: tools show up as `<id>_<tool>`.
- Remaining arguments — tool names. If none are given, ask the user what the tools should do.

## Steps

Show each file to the user before moving on.

1. Create the package next to the hub and set the git identity from `.ai/AGENTS.local.md`, if it exists:
   ```bash
   uv init --package --name shepard-<id> --python 3.14 ../shepard-<id>
   cd ../shepard-<id> && uv add fastmcp
   ```
2. Replace `src/shepard_<id>/__init__.py` and remove `[project.scripts]` from `pyproject.toml`:
   ```python
   from fastmcp import FastMCP

   mcp = FastMCP("<id>")


   @mcp.tool(annotations={"readOnlyHint": True})
   def <tool>(...) -> ...:
       ...
   ```
3. Register the server in `pyproject.toml`:
   ```toml
   [project.entry-points."shepard.servers"]
   <id> = "shepard_<id>:mcp"
   ```
4. Add one test, `tests/test_<id>.py`: open `fastmcp.Client(mcp)` in memory, list the tools, call one.
   Run `uv run python tests/test_<id>.py`.
5. Connect it to the hub. From the hub directory:
   ```bash
   uv pip install -e ../shepard-<id>
   uv run python -c 'from importlib.metadata import entry_points; print(entry_points(group="shepard.servers"))'
   ```
   The second command must list the new server. `uv sync` in the hub uninstalls it again.

## Rules

- Tools return plain values or dicts. Sync functions are fine; use `async def` when the client library is async.
- `readOnlyHint` only on tools that change nothing.
- Secrets come from env vars. List them for the user at the end.
- Nothing goes into the hub for one server.
