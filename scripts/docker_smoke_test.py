"""Run the Docker image the way Claude Desktop does and check that every tool works.

Usage: python scripts/docker_smoke_test.py IMAGE
"""

import json
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import anyio
from fpdf import FPDF
from mcp import Client
from mcp.client.stdio import StdioServerParameters

EXPECTED_TOOLS = ["list_collections", "search", "list_documents", "get_document"]


def write_pdf(path: Path, pages: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pdf = FPDF()
    pdf.set_font("helvetica", size=12)
    for text in pages:
        pdf.add_page()
        pdf.multi_cell(0, 8, text)
    pdf.output(str(path))


def docker(*args: str) -> str:
    return subprocess.run(["docker", *args], check=True, capture_output=True, text=True).stdout


async def exercise(image: str, root: Path, volume: str) -> None:
    params = StdioServerParameters(
        command="docker",
        args=[
            "run", "-i", "--rm", "--network", "none",
            "-v", f"{root}:/knowledge:ro", "-v", f"{volume}:/cache", image,
        ],
    )
    async with Client(params) as client:
        tools = [tool.name for tool in (await client.list_tools()).tools]
        assert tools == EXPECTED_TOOLS, tools

        async def call(name: str, **arguments: object) -> str:
            result = await client.call_tool(name, arguments)
            text = result.content[0].text
            assert not result.is_error, f"{name} failed: {text}"
            return text

        collections = json.loads(await call("list_collections"))["collections"]
        assert [(c["name"], c["documents"], c["pages"]) for c in collections] == [("manuals", 1, 2)], collections

        results = json.loads(await call("search", query="termination notice"))["results"]
        assert (results[0]["document"], results[0]["page"]) == ("guide.pdf", 2), results

        # No word in this question appears in the document, so only search by meaning can find the page.
        results = json.loads(await call("search", query="how do I get out of the deal early?"))["results"]
        assert results and (results[0]["document"], results[0]["page"]) == ("guide.pdf", 2), results

        documents = json.loads(await call("list_documents", collection="manuals"))["documents"]
        assert [d["document"] for d in documents] == ["guide.pdf"], documents

        text = await call("get_document", collection="manuals", document="guide", start_page=2)
        assert "thirty days notice" in text, text


def main(image: str) -> None:
    user = docker("run", "--rm", "--entrypoint", "id", image, "-u").strip()
    assert user != "0", "the image should not run as root"

    volume = f"mcp-knowledge-engine-smoke-{uuid.uuid4().hex[:8]}"
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary) / "knowledge"
        write_pdf(root / "manuals" / "guide.pdf", ["Installation steps.", "Termination requires thirty days notice."])
        try:
            anyio.run(exercise, image, root, volume)
            cached = docker("run", "--rm", "-v", f"{volume}:/cache", "--entrypoint", "find", image, "/cache/text", "-name", "*.json")
            assert cached.strip(), "extracted text was not written to the cache volume"
            anyio.run(exercise, image, root, volume)
        finally:
            subprocess.run(["docker", "volume", "rm", "-f", volume], capture_output=True)
    print(f"Smoke test passed for {image} (uid {user}, no network, search by meaning works, cache persisted)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
