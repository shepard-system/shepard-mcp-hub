import asyncio
from types import SimpleNamespace

from fastmcp import Client, FastMCP

import shepard_mcp_hub

demo = FastMCP("demo")


@demo.tool
def echo(text: str) -> str:
    return text


def test_hub_mounts_entry_points():
    fake = [SimpleNamespace(name="demo", load=lambda: demo)]
    shepard_mcp_hub.entry_points = lambda group: fake if group == "shepard.servers" else []

    async def check():
        async with Client(shepard_mcp_hub.build()) as client:
            assert [t.name for t in await client.list_tools()] == ["demo_echo"]
            assert (await client.call_tool("demo_echo", {"text": "hi"})).data == "hi"

    asyncio.run(check())


if __name__ == "__main__":
    test_hub_mounts_entry_points()
    print("ok")
