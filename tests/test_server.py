import json

import anyio
from conftest import write_pdf
from mcp import Client

from mcp_knowledge_engine.server import build_server


def call(library, tool, **arguments):
    async def run():
        async with Client(build_server(library)) as client:
            return await client.call_tool(tool, arguments)

    return anyio.run(run)


def call_json(library, tool, **arguments):
    result = call(library, tool, **arguments)
    assert not result.is_error, result.content[0].text
    return json.loads(result.content[0].text)


def test_exposes_four_read_only_tools(make_library):
    async def run():
        async with Client(build_server(make_library())) as client:
            return (await client.list_tools()).tools

    tools = anyio.run(run)

    assert [tool.name for tool in tools] == ["list_collections", "search", "list_documents", "get_document"]
    assert all(tool.annotations.read_only_hint for tool in tools)


def test_search_covers_all_collections_or_one(root, make_library):
    write_pdf(root / "legal" / "nda.pdf", ["shared term about contracts"])
    write_pdf(root / "research" / "paper.pdf", ["shared term about experiments"])
    library = make_library()

    everywhere = call_json(library, "search", query="shared term")
    only_research = call_json(library, "search", query="shared term", collection="research")

    assert {r["collection"] for r in everywhere["results"]} == {"legal", "research"}
    assert [(r["collection"], r["document"], r["page"]) for r in only_research["results"]] == [
        ("research", "paper.pdf", 1)
    ]
    assert "**shared**" in only_research["results"][0]["excerpt"]


def test_search_respects_max_results_and_explains_empty_results(root, make_library):
    write_pdf(root / "c" / "many.pdf", ["needle"] * 8)
    library = make_library()

    assert len(call_json(library, "search", query="needle", max_results=3)["results"]) == 3
    assert "No matching pages" in call_json(library, "search", query="haystack")["note"]


def test_unknown_collection_is_a_tool_error(root, make_library):
    (root / "alpha").mkdir()

    result = call(make_library(), "search", query="x", collection="beta")

    assert result.is_error
    assert "Available collections: alpha" in result.content[0].text


def test_list_collections_and_documents(root, make_library):
    write_pdf(root / "legal" / "contracts" / "nda.pdf", ["one", "two"])
    library = make_library()

    collections = call_json(library, "list_collections")["collections"]
    documents = call_json(library, "list_documents", collection="legal")["documents"]

    assert collections == [{"name": "legal", "description": "", "documents": 1, "pages": 2, "status": "ready"}]
    assert [(d["document"], d["pages"], d["status"]) for d in documents] == [("contracts/nda.pdf", 2, "ok")]


def test_list_collections_when_root_is_empty(make_library):
    response = call_json(make_library(), "list_collections")

    assert response["collections"] == []
    assert "no collections yet" in response["note"]


def test_get_document_by_file_name_and_page_range(root, make_library):
    write_pdf(root / "manuals" / "guide.pdf", ["page one text", "page two text", "page three text"])

    text = call(make_library(), "get_document", collection="manuals", document="guide", start_page=2, end_page=3)

    body = text.content[0].text
    assert body.startswith("# guide.pdf (collection: manuals), pages 2-3 of 3")
    assert "page one" not in body and "page two text" in body and "page three text" in body


def test_get_document_truncates_and_says_where_to_continue(root, make_library):
    write_pdf(root / "manuals" / "long.pdf", ["word " * 200, "word " * 200, "word " * 200])

    body = call(make_library(max_document_chars=1500), "get_document", collection="manuals", document="long.pdf")

    text = body.content[0].text
    assert "pages 1-1 of 3" in text
    assert "start_page=2" in text


def test_get_document_rejects_pages_out_of_range(root, make_library):
    write_pdf(root / "manuals" / "short.pdf", ["only page"])

    result = call(make_library(), "get_document", collection="manuals", document="short.pdf", start_page=5)

    assert result.is_error
    assert "has pages 1-1" in result.content[0].text
