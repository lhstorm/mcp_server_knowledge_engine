# Docker MCP Registry submission

`knowledge-engine/` holds the two files a [Docker MCP Registry](https://github.com/docker/mcp-registry) entry
needs, in the registry's format. They are kept here so they stay in step with the code. The registry itself is
the place they get submitted.

| File | Purpose |
|------|---------|
| `server.yaml` | Catalog entry: the image Docker builds from this repository, the folder mount, and the one setting users fill in (`root`) |
| `tools.json` | The four tools, generated from the server. `tests/test_registry.py` fails if it goes stale; regenerate it with `python scripts/generate_tools_json.py` |

In Docker's MCP Toolkit, users pick one folder (`root`). It is mounted read-only at `/knowledge`, extracted text
is kept in the `mcp-knowledge-engine-cache` volume, and the container runs without network access.

## Before submitting

1. **Build and run the image locally.**

   ```bash
   docker build -t mcp-knowledge-engine .
   docker run -i --rm -v ~/knowledge:/knowledge:ro -v mcp-knowledge-engine-cache:/cache mcp-knowledge-engine
   ```

   Connect it to Claude Desktop as the README describes and try each tool.
2. **Set `source.commit`.** Replace `REPLACE_WITH_COMMIT_SHA` in `server.yaml` with the full commit SHA on the
   default branch that contains the Dockerfile. The registry builds the image from that commit.
3. **Check the icon.** `about.icon` points at the GitHub avatar for `lhstorm`. Replace it with a dedicated
   square image if you have one.

## Submitting

1. Fork `docker/mcp-registry` and copy `knowledge-engine/` to `servers/knowledge-engine/` in the fork.
2. Follow its CONTRIBUTING guide to validate and test (`task validate`, `task build -- --tools knowledge-engine`,
   and `task catalog -- knowledge-engine`). Import the result into Docker Desktop with
   `docker mcp catalog import`.
3. Open a pull request against `docker/mcp-registry`.
