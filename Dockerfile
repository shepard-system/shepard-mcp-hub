# Hub over HTTP with the mailbox server. Build from this folder:
#   docker build --build-context mailbox=../shepard-mcp-hub-mailbox -t shepard-mcp-hub .
# Run:
#   docker run -e SHEPARD_HUB_TOKEN=... -p 8000:8000 -v shepard-mailbox:/data shepard-mcp-hub
FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim

# Same layout as the workspace, so the path sources in pyproject.toml resolve.
WORKDIR /src/shepard-mcp-hub
COPY --from=mailbox pyproject.toml README.md LICENSE /src/shepard-mcp-hub-mailbox/
COPY --from=mailbox src /src/shepard-mcp-hub-mailbox/src
COPY pyproject.toml uv.lock README.md LICENSE ./
COPY src src
RUN uv sync --frozen --no-dev --extra mailbox \
    && useradd --system shepard && mkdir /data && chown shepard /data

USER shepard
VOLUME /data
EXPOSE 8000
ENV FASTMCP_TRANSPORT=http FASTMCP_HOST=0.0.0.0 FASTMCP_PORT=8000 MAILBOX_DB=/data/mail.db
CMD ["/src/shepard-mcp-hub/.venv/bin/shepard-mcp-hub"]
