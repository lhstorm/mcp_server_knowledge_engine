from collections.abc import Iterator
from contextlib import contextmanager
from typing import Annotated, Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import Field

from . import __version__
from .library import Library, LookupFailed

_READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False)
_MAX_RESULTS_CAP = 50


def build_server(library: Library) -> MCPServer:
    settings = library.settings
    server = MCPServer(
        "knowledge-engine",
        title="Knowledge Engine",
        version=__version__,
        instructions=_instructions(library),
    )

    @server.tool(
        annotations=_READ_ONLY,
        description=(
            "List the document collections available to search, with their descriptions, document and page counts, "
            "and whether they are still being indexed. Each collection is a folder of PDFs."
        ),
    )
    def list_collections() -> dict[str, Any]:
        library.refresh()
        response: dict[str, Any] = {"collections": [collection.summary() for collection in library.collections()]}
        if not response["collections"]:
            response["note"] = "There are no collections yet. Add a folder of PDFs under the knowledge root."
        return response

    @server.tool(
        annotations=_READ_ONLY,
        description=(
            "Search the PDF collections. Returns the best-matching passages, each with its collection, document, "
            "page number and an excerpt with matching words in bold. Ask in plain language or use the documents' "
            "own terms; when search by meaning is enabled, passages that answer the question in different words "
            "are found too. Use get_document to read a matching page in full."
        ),
    )
    def search(
        query: Annotated[
            str,
            Field(
                description=(
                    "A question or keywords. Put an exact phrase in double quotes to prefer passages containing it."
                )
            ),
        ],
        collection: Annotated[
            str | None, Field(description="Collection to search. Leave empty to search every collection.")
        ] = None,
        max_results: Annotated[
            int | None, Field(description=f"How many results to return (default {settings.max_results}, at most 50).")
        ] = None,
    ) -> dict[str, Any]:
        library.refresh()
        limit = max(1, min(max_results or settings.max_results, _MAX_RESULTS_CAP))
        with _user_errors():
            targets = [library.get(collection)] if collection else library.collections()
        results = library.search(query, targets, limit)
        response: dict[str, Any] = {"query": query, "results": results}
        notes = []
        indexing = [target.name for target in targets if target.indexing]
        if indexing:
            notes.append(f"Still indexing {', '.join(indexing)}; results may be incomplete.")
        embedding = [target.name for target in targets if target.embedding and target.name not in indexing]
        if embedding and library.semantic:
            notes.append(f"Search by meaning is still being prepared for {', '.join(embedding)}; keyword matches only.")
        if not targets:
            notes.append("There are no collections yet. Add a folder of PDFs under the knowledge root.")
        elif not results:
            notes.append("No matching pages. Try fewer or different words.")
        elif library.weak_match(results):
            notes.append(
                "None of these passages looks closely related to the question; the collections may not cover it."
            )
        if notes:
            response["note"] = " ".join(notes)
        return response

    @server.tool(
        annotations=_READ_ONLY,
        description=(
            "List the documents in one collection with their page counts and indexing status. Documents in "
            "subfolders are shown with their path inside the collection."
        ),
    )
    def list_documents(
        collection: Annotated[str, Field(description="Collection name from list_collections.")],
    ) -> dict[str, Any]:
        library.refresh()
        with _user_errors():
            target = library.get(collection)
        response: dict[str, Any] = {"collection": target.name, "documents": target.documents()}
        if target.indexing:
            response["note"] = "Still indexing; more documents may appear shortly."
        return response

    @server.tool(
        annotations=_READ_ONLY,
        description=(
            "Read the text of a document, optionally limited to a page range. Long documents are cut off at a size "
            "limit; the reply then says which page to continue from."
        ),
    )
    def get_document(
        collection: Annotated[str, Field(description="Collection name from list_collections.")],
        document: Annotated[
            str, Field(description="Document path from list_documents or search, or just its file name.")
        ],
        start_page: Annotated[int, Field(description="First page to return.")] = 1,
        end_page: Annotated[int | None, Field(description="Last page to return. Leave empty for the end.")] = None,
    ) -> str:
        library.refresh()
        with _user_errors():
            target = library.get(collection)
            doc_id = target.resolve_document(document)
            pages = target.pages(doc_id)
            return _render_pages(target.name, doc_id, pages, start_page, end_page, settings.max_document_chars)

    return server


def _render_pages(
    collection: str, doc_id: str, pages: tuple[str, ...], start_page: int, end_page: int | None, max_chars: int
) -> str:
    total = len(pages)
    if total == 0:
        raise LookupFailed(f"'{doc_id}' has no pages.")
    last = total if end_page is None else min(end_page, total)
    if not 1 <= start_page <= total or last < start_page:
        raise LookupFailed(f"'{doc_id}' has pages 1-{total}; asked for {start_page}-{end_page or total}.")

    parts: list[str] = []
    used = 0
    shown_until = start_page - 1
    for number in range(start_page, last + 1):
        block = f"## Page {number}\n\n{pages[number - 1] or '(no text on this page)'}\n"
        if used + len(block) > max_chars:
            if not parts:
                parts.append(block[:max_chars] + "…\n")
                shown_until = number
            break
        parts.append(block)
        used += len(block)
        shown_until = number

    header = f"# {doc_id} (collection: {collection}), pages {start_page}-{shown_until} of {total}\n"
    footer = ""
    if shown_until < last:
        footer = (
            f"\n[Truncated at the {max_chars:,}-character limit. "
            f"Call get_document with start_page={shown_until + 1} to continue.]"
        )
    return header + "\n" + "\n".join(parts) + footer


def _instructions(library: Library) -> str:
    library.refresh(wait=False)
    names = [collection.name for collection in library.collections()]
    available = f"Collections at startup: {', '.join(names)}." if names else "No collections were found at startup."
    return (
        "Searches the user's local PDF collections. Each collection is a folder of PDFs. "
        f"{available} Call list_collections for the current list, search to find relevant pages, "
        "and get_document to read them. Cite the document and page number when you use what you find."
    )


@contextmanager
def _user_errors() -> Iterator[None]:
    try:
        yield
    except LookupFailed as exc:
        raise ToolError(str(exc)) from exc
