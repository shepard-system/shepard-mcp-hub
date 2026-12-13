"""Settings from env, read on the first call.

DEMO_TOKEN   required. Credential for the backend.
DEMO_SPACES  required. Comma-separated allowlist of spaces (projects, repos, schemas...), "*" for all.
"""

import os
from dataclasses import dataclass

from fastmcp.exceptions import ToolError

MAX_LIMIT = 100


@dataclass(frozen=True)
class Config:
    token: str
    spaces: frozenset[str]

    @classmethod
    def from_env(cls) -> Config:
        token = os.environ.get("DEMO_TOKEN")
        spaces = os.environ.get("DEMO_SPACES")
        if not token or not spaces:
            raise ToolError("DEMO_TOKEN and DEMO_SPACES must be set")
        return cls(token, frozenset(s.strip() for s in spaces.split(",") if s.strip()))

    def check_space(self, space: str) -> None:
        if "*" not in self.spaces and space not in self.spaces:
            raise ToolError(f"space {space!r} is not allowed")
