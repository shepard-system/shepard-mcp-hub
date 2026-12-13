"""Tools. Names have no prefix: the hub adds "demo_"."""

from typing import Annotated

from fastmcp.exceptions import ToolError
from pydantic import Field

from ..lib.config import MAX_LIMIT
from ..runtime import client, config
from ..server import mcp

READ_ONLY = {"readOnlyHint": True}

Space = Annotated[str, Field(description="Space name, one of the allowed spaces")]
Limit = Annotated[int, Field(ge=1, le=MAX_LIMIT, description="Maximum number of results")]


@mcp.tool(annotations=READ_ONLY)
def list_items(space: Space, limit: Limit = 50) -> dict:
    """List items in one space."""
    config().check_space(space)
    items = client().list_items(space, limit)
    return {"space": space, "items": items, "count": len(items)}


@mcp.tool(annotations=READ_ONLY)
def get_item(space: Space, item_id: Annotated[str, Field(description="Item id from list_items")]) -> dict:
    """Return one item."""
    config().check_space(space)
    item = client().get_item(space, item_id)
    if item is None:
        raise ToolError(f"item {item_id!r} not found in {space!r}")
    return item


@mcp.tool(annotations=READ_ONLY)
def search_items(query: str, limit: Limit = 50) -> dict:
    """Search items by text in all allowed spaces."""
    cfg = config()
    hits = [h for h in client().search(query, MAX_LIMIT) if "*" in cfg.spaces or h["space"] in cfg.spaces]
    return {"query": query, "items": hits[:limit], "count": len(hits[:limit])}
