"""Write registry/knowledge-engine/tools.json from the tools the server actually exposes."""

import json
import sys
import tempfile
from pathlib import Path

import anyio
from mcp import Client

from mcp_knowledge_engine.library import Library
from mcp_knowledge_engine.server import build_server
from mcp_knowledge_engine.settings import Settings

OUTPUT = Path(__file__).resolve().parent.parent / "registry" / "knowledge-engine" / "tools.json"


def tool_definitions() -> list[dict]:
    async def run() -> list[dict]:
        with tempfile.TemporaryDirectory() as temporary:
            library = Library(Settings(root=Path(temporary), cache_dir=Path(temporary) / ".cache"))
            try:
                async with Client(build_server(library)) as client:
                    tools = (await client.list_tools()).tools
            finally:
                library.close()
        return [{"name": t.name, "description": t.description, "inputSchema": t.input_schema} for t in tools]

    return anyio.run(run)


def render() -> str:
    return json.dumps(tool_definitions(), indent=2) + "\n"


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(), encoding="utf-8")
    print(f"Wrote {OUTPUT}", file=sys.stderr)
