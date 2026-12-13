"""Resources. Mounted in the hub, "demo://spaces" becomes "demo://demo/spaces"."""

from ..runtime import config
from ..server import mcp


@mcp.resource("demo://spaces")
def spaces() -> dict:
    """Spaces this server may read."""
    return {"spaces": sorted(config().spaces)}
