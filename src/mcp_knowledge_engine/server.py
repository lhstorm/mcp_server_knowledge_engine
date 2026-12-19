from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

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

    @server.tool(annotations=_READ_ONLY)
    def list_collections() -> dict[str, Any]:
        """List the document collections available to search, with their descriptions, document and page counts,
        and whether they are still being indexed. Each collection is a folder of PDFs."""
        library.refresh()
        response: dict[str, Any] = {"collections": [collection.summary() for collection in library.collections()]}
        if not response["collections"]:
            response["note"] = "There are no collections yet. Add a folder of PDFs under the knowledge root."
        return response

    @server.tool(annotations=_READ_ONLY)
    def search(query: str, collection: str | None = None, max_results: int | None = None) -> dict[str, Any]:
        """Full-text search over the PDF collections. Returns the best-matching pages, each with its collection,
        document, page number and an excerpt with the matching words in bold. Leave `collection` empty to search
        every collection. Use get_document to read a matching page in full."""
        library.refresh()
        limit = max(1, min(max_results or settings.max_results, _MAX_RESULTS_CAP))
        with _user_errors():
            targets = [library.get(collection)] if collection else library.collections()
        results = [result for target in targets for result in target.search(query, limit)]
        results.sort(key=lambda result: result["score"], reverse=True)
        response: dict[str, Any] = {"query": query, "results": results[:limit]}
        notes = []
        indexing = [target.name for target in targets if target.indexing]
        if indexing:
            notes.append(f"Still indexing {', '.join(indexing)}; results may be incomplete.")
        if not targets:
            notes.append("There are no collections yet. Add a folder of PDFs under the knowledge root.")
        elif not results:
            notes.append("No matching pages. Try fewer or different words.")
        if notes:
            response["note"] = " ".join(notes)
        return response

    @server.tool(annotations=_READ_ONLY)
    def list_documents(collection: str) -> dict[str, Any]:
        """List the documents in one collection with their page counts and indexing status. Documents in
        subfolders are shown with their path inside the collection."""
        library.refresh()
        with _user_errors():
            target = library.get(collection)
        response: dict[str, Any] = {"collection": target.name, "documents": target.documents()}
        if target.indexing:
            response["note"] = "Still indexing; more documents may appear shortly."
        return response

    @server.tool(annotations=_READ_ONLY)
    def get_document(collection: str, document: str, start_page: int = 1, end_page: int | None = None) -> str:
        """Read the text of a document, optionally limited to a page range. `document` can be the path from
        list_documents or just the file name. Long documents are cut off at a size limit; the reply then says
        which page to continue from."""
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
