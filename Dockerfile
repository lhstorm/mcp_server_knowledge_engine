FROM python:3.13-slim AS build
WORKDIR /src
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip wheel --no-cache-dir --wheel-dir /wheels .

FROM python:3.13-slim
LABEL org.opencontainers.image.title="mcp-knowledge-engine" \
      org.opencontainers.image.description="MCP server that makes folders of PDFs searchable" \
      org.opencontainers.image.source="https://github.com/lhstorm/mcp_server_knowledge_engine" \
      org.opencontainers.image.licenses="MIT"
COPY --from=build /wheels /wheels
RUN pip install --no-cache-dir --no-index /wheels/*.whl \
    && rm -rf /wheels \
    && useradd --create-home --uid 1000 app \
    && mkdir -p /knowledge /cache \
    && chown app:app /cache
ENV KNOWLEDGE_ROOT=/knowledge \
    KNOWLEDGE_CACHE_DIR=/cache \
    KNOWLEDGE_MODEL_DIR=/opt/models \
    PYTHONUNBUFFERED=1
# The registry runs this image without network access, so the search models ship inside it.
RUN mcp-knowledge-engine download-models && chmod -R a+rX /opt/models
ENV HF_HUB_OFFLINE=1
USER app
VOLUME ["/cache"]
ENTRYPOINT ["mcp-knowledge-engine"]
