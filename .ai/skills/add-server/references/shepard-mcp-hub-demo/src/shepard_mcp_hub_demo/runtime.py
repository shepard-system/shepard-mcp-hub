"""Opens the client on first use and closes it when the hub stops.

Never read config or connect at import or in the lifespan: if either fails in one
mounted server, the whole hub stops.
"""

from functools import cache

from fastmcp.server.lifespan import lifespan

from .lib.client import Client
from .lib.config import Config


@cache
def config() -> Config:
    return Config.from_env()


@cache
def client() -> Client:
    return Client(config().token)


@lifespan
async def runtime(server):
    yield {}
    if client.cache_info().currsize:  # close only what was opened
        client().close()
