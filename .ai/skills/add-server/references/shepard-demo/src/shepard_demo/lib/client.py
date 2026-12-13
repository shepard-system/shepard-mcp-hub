"""Stand-in for the real client: vendor SDK, HTTP API, database driver.

Replace the body, keep the shape: plain methods, plain return values, no MCP types.
A sync client is fine: FastMCP runs sync tools in a threadpool.
"""


class Client:
    def __init__(self, token: str):
        self.token = token
        self._data = {"main": {"1": "first item", "2": "second item"}}

    def list_items(self, space: str, limit: int) -> list[dict]:
        return [{"id": k, "text": v} for k, v in self._data.get(space, {}).items()][:limit]

    def get_item(self, space: str, item_id: str) -> dict | None:
        text = self._data.get(space, {}).get(item_id)
        return None if text is None else {"id": item_id, "text": text}

    def search(self, query: str, limit: int) -> list[dict]:
        hits = [
            {"space": space, "id": k, "text": v}
            for space, items in self._data.items()
            for k, v in items.items()
            if query.lower() in v.lower()
        ]
        return hits[:limit]

    def close(self) -> None:
        pass
