import asyncio
import os

os.environ.update(DEMO_TOKEN="test", DEMO_SPACES="main")

from fastmcp import Client  # noqa: E402

from shepard_mcp_hub_demo.server import mcp  # noqa: E402


def test_demo():
    async def check():
        async with Client(mcp) as c:
            assert {t.name for t in await c.list_tools()} == {"list_items", "get_item", "search_items"}
            assert (await c.call_tool("get_item", {"space": "main", "item_id": "1"})).data["text"] == "first item"
            assert (await c.call_tool("list_items", {"space": "other"}, raise_on_error=False)).is_error

    asyncio.run(check())


if __name__ == "__main__":
    test_demo()
    print("ok")
