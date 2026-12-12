from importlib.metadata import entry_points

from fastmcp import FastMCP


def build() -> FastMCP:
    """Mount every installed server package under its entry point name."""
    hub = FastMCP("shepard")
    for ep in entry_points(group="shepard.servers"):
        hub.mount(ep.load(), namespace=ep.name)
    return hub


def main() -> None:
    build().run()
