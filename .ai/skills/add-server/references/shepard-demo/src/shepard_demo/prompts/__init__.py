"""Prompts. Mounted in the hub, "summarize_space" becomes "demo_summarize_space"."""

from ..server import mcp


@mcp.prompt
def summarize_space(space: str) -> str:
    """Summarize one space."""
    return f"List the items in space {space!r} with the demo tools and summarize them in five bullet points."
