"""Assembles the server. The hub loads `mcp` through the entry point in pyproject.toml."""

from fastmcp import FastMCP

from .runtime import runtime

mcp = FastMCP("demo", lifespan=runtime)

# Each module registers its parts on import. Drop the ones the server does not need.
from . import prompts, resources, tools  # noqa: E402, F401
