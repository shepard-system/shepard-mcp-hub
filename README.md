# shepard-mcp-hub

**The Gate** — the MCP hub of [shepard-system](https://github.com/shepard-system).

One MCP endpoint for every server you choose to install. The hub ships with no
servers. Each server is its own Python package, found at startup through the
`shepard.servers` entry point group and mounted under its entry point name.

Built on [FastMCP](https://github.com/PrefectHQ/fastmcp). The hub itself is
about a dozen lines: find the entry points, mount them, run.

## Run

```bash
uv sync
uv run shepard-mcp-hub   # stdio
```

Add it to Claude Code:

```bash
claude mcp add shepard -- uv --directory /path/to/shepard-mcp-hub run shepard-mcp-hub
```

With no servers installed, the hub starts and lists no tools.

Over HTTP, set `FASTMCP_TRANSPORT=http` (plus `FASTMCP_HOST`, `FASTMCP_PORT`) and a bearer token in
`SHEPARD_HUB_TOKEN`; the hub refuses to serve HTTP without it. The `Dockerfile` builds this setup with
the [mailbox](https://github.com/shepard-system/shepard-mcp-hub-mailbox) server.

## Write a server

A server is a package that depends on `fastmcp` and exposes a `FastMCP` instance:

```python
# shepard_mcp_hub_demo/__init__.py
from fastmcp import FastMCP

mcp = FastMCP("demo")

@mcp.tool
def echo(text: str) -> str:
    return text
```

Register it in the server's `pyproject.toml`:

```toml
[project.entry-points."shepard.servers"]
demo = "shepard_mcp_hub_demo:mcp"
```

Install it into the hub's environment (`uv pip install -e /path/to/shepard-mcp-hub-demo`)
and restart the hub. The entry point name becomes the namespace: `echo` shows up
as `demo_echo`.

## Test

```bash
uv run python tests/test_hub.py
```

## License

[MIT](LICENSE)
