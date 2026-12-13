import hmac
import os
from importlib.metadata import entry_points

import fastmcp
from fastmcp import FastMCP
from fastmcp.server.auth.providers.debug import DebugTokenVerifier


def build() -> FastMCP:
    """Mount every installed server package under its entry point name."""
    token = os.getenv("SHEPARD_HUB_TOKEN", "").encode()
    # Bearer auth for HTTP (stdio ignores it). The verifier runs our callable: a constant-time compare.
    auth = DebugTokenVerifier(validate=lambda t: hmac.compare_digest(t.encode(), token),
                              client_id="shepard") if token else None
    hub = FastMCP("shepard", auth=auth)
    for ep in entry_points(group="shepard.servers"):
        hub.mount(ep.load(), namespace=ep.name)
    return hub


def main() -> None:
    """Transport comes from FastMCP settings: FASTMCP_TRANSPORT=http, FASTMCP_HOST, FASTMCP_PORT."""
    hub = build()
    if fastmcp.settings.transport != "stdio" and hub.auth is None:
        raise SystemExit("Set SHEPARD_HUB_TOKEN before serving over HTTP")
    hub.run()
