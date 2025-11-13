# Multi-stage build for MCP Server Knowledge Engine
FROM python:3.11-slim as builder

# Set working directory
WORKDIR /build

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Final stage
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install runtime dependencies (if any needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local

# Make sure scripts in .local are usable
ENV PATH=/root/.local/bin:$PATH

# Create directories for PDFs, markdown, and config
RUN mkdir -p /app/pdfs /app/markdown /app/config && \
    chmod 755 /app/pdfs /app/markdown /app/config

# Copy application files
COPY server.py config.py manage_server.py generate_mcp_config.py convert_pdfs.py ./
COPY examples/ ./examples/

# Create a default config if none is mounted
COPY server_config.json /app/config/server_config.json.example

# Set environment variables with defaults
ENV PDF_FOLDER=/app/pdfs
ENV MARKDOWN_FOLDER=/app/markdown
ENV PYTHONUNBUFFERED=1

# Create a non-root user (optional but recommended for security)
# Commented out by default since MCP servers often need specific permissions
# RUN useradd -m -u 1000 mcp && chown -R mcp:mcp /app
# USER mcp

# Volume mount points for data persistence
VOLUME ["/app/pdfs", "/app/markdown", "/app/config"]

# Health check to ensure the server is responsive
# Note: MCP servers use stdio, so this is a basic process check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD pgrep -f "python.*server.py" || exit 1

# Entry point for the MCP server
# The server uses stdio for communication (standard MCP protocol)
ENTRYPOINT ["python", "server.py"]

# Default command (can be overridden)
CMD []
