# Agent Instructions — shepard-mcp-hub

For AI coding agents (Claude Code, Codex, Gemini CLI) working in this repository.
`CLAUDE.md`, `AGENTS.md` and `GEMINI.md` are symlinks to this file — edit `.ai/AGENTS.md` only.
If `.ai/AGENTS.local.md` exists, read it too: private, machine-local rules that extend this file. It is gitignored — never commit it.

## What This Is

**The Gate** — the MCP hub of shepard-system. One MCP endpoint for every installed server package.
The hub ships with no servers. At startup it finds them through the `shepard.servers` entry point
group and mounts each one under its entry point name.

- All hub code is `src/shepard_mcp_hub/__init__.py`: `build()` and `main()`.
- Built on [FastMCP](https://gofastmcp.com) 4.x. Python 3.14+, uv, `uv_build`.
- Transport: stdio by default. `FASTMCP_TRANSPORT=http` serves HTTP and then needs `SHEPARD_HUB_TOKEN`
  (bearer auth). The `Dockerfile` builds the HTTP hub with the mailbox server.

## Rules

- The maintainer must understand and approve every change. Work in small steps; explain each one before the next.
- Before writing code, check whether FastMCP already does it (mount, proxy, middleware, auth, transforms).
  Read its source in `.venv`, not your memory of an older version.
- Server-specific code never goes into the hub. It lives in the server's own repo.
- Do not bring features back from the old hub just because they existed there.

## Commands

```bash
uv sync                          # install
uv run shepard-mcp-hub           # run (stdio; HTTP: see Dockerfile)
uv run python tests/test_hub.py  # test, must print "ok"
```

Servers are optional extras of the hub: `uv sync --extra mailbox` installs one. A plain `uv sync`
removes them again.

## Server Contract

A server is a separate package that exposes a `FastMCP` instance and registers it:

```toml
[project.entry-points."shepard.servers"]
demo = "shepard_mcp_hub_demo:mcp"
```

The entry point name is the namespace: tool `echo` of `demo` becomes `demo_echo`.

Naming: repo and PyPI package `shepard-mcp-hub-<id>`, import package `shepard_mcp_hub_<id>`,
entry point `<id>`.

## Skills

Read the skill before the task. Claude Code also discovers them through `.claude/skills` (symlink).

| Skill | Use when |
|-------|----------|
| [`add-server`](skills/add-server/SKILL.md) | Creating a new server package for the hub |

## Release

1. Set the version in `pyproject.toml` and add its section to `CHANGELOG.md`.
2. Commit, then tag `vX.Y.Z` and push the tag. The `Release` workflow checks that the tag matches
   `pyproject.toml` and makes the GitHub release from the `CHANGELOG.md` section.

## Git

- Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`.
- Never commit `.env` or `*.local.md`.
