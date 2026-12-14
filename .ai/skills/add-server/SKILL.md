---
name: add-server
description: Scaffold a new MCP server package for shepard-mcp-hub in its own repo
argument-hint: <server-id> [tool-names...]
disable-model-invocation: true
---

# Scaffold a New Server Package

A server is its own repo and package, `shepard-mcp-hub-<id>`, next to the hub. The hub finds it through
the `shepard.servers` entry point. Nothing in the hub changes.

Build every server from the template `${CLAUDE_SKILL_DIR}/references/shepard-mcp-hub-demo/`: a working
server, checked mounted in the hub.

## Input

- `$ARGUMENTS[0]` — server id, lowercase (e.g. `notion`). It becomes the namespace: tools show up as `<id>_<tool>`.
- Remaining arguments — tool names. If none are given, ask the user what the tools should do.

## Template

```
shepard-mcp-hub-demo/
├── pyproject.toml             # entry point: demo = "shepard_mcp_hub_demo.server:mcp"
├── src/shepard_mcp_hub_demo/
│   ├── server.py              # mcp = FastMCP("demo", lifespan=runtime), imports the parts below
│   ├── runtime.py             # config() and client() open on the first call, the lifespan closes the client
│   ├── lib/config.py          # env vars, allowlist, MAX_LIMIT
│   ├── lib/client.py          # stand-in for the real client
│   ├── tools/__init__.py      # list_items, get_item, search_items
│   ├── prompts/__init__.py    # summarize_space
│   └── resources/__init__.py  # demo://spaces
└── tests/test_demo.py
```

## Steps

Show each file to the user before moving on.

1. Copy the template next to the hub and rename it:
   ```bash
   cp -R "${CLAUDE_SKILL_DIR}/references/shepard-mcp-hub-demo" ../shepard-mcp-hub-<id>
   cd ../shepard-mcp-hub-<id>
   mv src/shepard_mcp_hub_demo src/shepard_mcp_hub_<id> && mv tests/test_demo.py tests/test_<id>.py
   ```
   In every file replace `shepard-mcp-hub-demo`, `shepard_mcp_hub_demo`, `DEMO_`, `demo://`, the entry point key and
   `FastMCP("demo")` with the new id, and "demo" in docstrings. `grep -rni demo .` must find nothing.
2. `git init`, set the git identity from the hub's `.ai/AGENTS.local.md` if it exists, then `uv sync`.
3. `lib/client.py`: replace the stand-in with the real client. `lib/config.py`: its env vars, the
   allowlist, `MAX_LIMIT`.
4. `tools/`: replace the three tools with the requested ones. Keep the shape: check the allowlist,
   call the client, return a dict.
5. Remove what the server does not need: `prompts/`, `resources/` (and their names in the import line
   of `server.py`), the lifespan in `runtime.py` if the client has nothing to close.
6. Update the test. `uv run python tests/test_<id>.py` must print `ok`.
7. Connect it to the hub. From the hub directory:
   ```bash
   uv add --optional <id> --editable ../shepard-mcp-hub-<id>
   uv sync --extra <id>
   uv run python -c 'from importlib.metadata import entry_points; print(entry_points(group="shepard.servers"))'
   ```
   The last command must list the new server. A plain `uv sync` in the hub removes it again.
8. List the env vars for the user.

## Rules

The shape the hub works best with. Each point was checked against FastMCP 4.2.9 mounted in the hub.

- `server.py` exposes one `mcp`. The entry point loads it.
- Importing the package does nothing else: no env reads, no network. One failed import stops the hub.
- Config and client open on the first call (`runtime.py`, `@cache`); missing config raises `ToolError`.
  The lifespan only closes and never raises: one failing lifespan stops the whole hub.
- Tool names have no prefix: the hub adds `<id>_`.
- Typed parameters, `Field(description=...)` where the name is not enough, a docstring. FastMCP does
  not parse `Args:` sections into parameter descriptions.
- Tools return a `dict`: the agent gets structured content and an output schema.
- Every tool checks the allowlist. Every list or search takes a `limit` capped by `MAX_LIMIT`.
- Read-only by default (`READ_ONLY`). Write tools only when the user asks, and without that annotation.
- Expected errors raise `ToolError`. The text of any other exception also reaches the agent, so never
  put secrets in exception messages.
- A sync client is fine: FastMCP runs sync tools in a threadpool. Use `async def` when the client is async.
- No server code goes into the hub: only its extra in `pyproject.toml` and `uv.lock`.
