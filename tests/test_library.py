import os

import pytest
from conftest import write_collection_file, write_pdf

from mcp_knowledge_engine import library as library_module
from mcp_knowledge_engine.library import LookupFailed


def search_docs(library, collection, query):
    results = library.search(query, [library.get(collection)], limit=10)
    return [(result["document"], result["page"]) for result in results]


def test_each_subfolder_is_a_collection(root, make_library):
    write_pdf(root / "legal" / "nda.pdf", ["confidential information"])
    write_pdf(root / "research" / "paper.pdf", ["attention mechanism"])
    write_pdf(root / ".hidden" / "secret.pdf", ["should not appear"])
    (root / "empty").mkdir()
    write_collection_file(root / "legal", description="Contracts", keywords=["confidential"])
    library = make_library()

    library.sync_all()

    assert [c.name for c in library.collections()] == ["empty", "legal", "research"]
    legal = library.get("LEGAL")
    assert legal.description == "Contracts"
    assert legal.summary() == {"name": "legal", "description": "Contracts", "documents": 1, "pages": 1, "status": "ready"}


def test_pdfs_in_the_root_form_their_own_collection(root, make_library):
    write_pdf(root / "loose.pdf", ["loose page"])
    write_pdf(root / "sub" / "nested.pdf", ["nested page"])
    library = make_library()

    library.sync_all()

    root_collection = library.get(root.name)
    assert [d["document"] for d in root_collection.documents()] == ["loose.pdf"]
    assert [d["document"] for d in library.get("sub").documents()] == ["nested.pdf"]


def test_same_file_name_in_different_subfolders_stays_separate(root, make_library):
    write_pdf(root / "docs" / "v1" / "guide.pdf", ["version one wording"])
    write_pdf(root / "docs" / "v2" / "guide.pdf", ["version two wording"])
    library = make_library()
    library.sync_all()
    docs = library.get("docs")

    assert search_docs(library, "docs", "one") == [("v1/guide.pdf", 1)]
    assert search_docs(library, "docs", "two") == [("v2/guide.pdf", 1)]
    with pytest.raises(LookupFailed, match="matches several documents"):
        docs.resolve_document("guide")
    assert docs.resolve_document("V2/Guide.pdf") == "v2/guide.pdf"


def test_added_changed_and_removed_files_are_picked_up_without_restart(root, make_library):
    write_pdf(root / "notes" / "a.pdf", ["alpha original"])
    library = make_library()
    library.refresh()
    notes = library.get("notes")
    assert search_docs(library, "notes", "alpha") == [("a.pdf", 1)]

    write_pdf(root / "notes" / "b.pdf", ["bravo added later"])
    library.refresh()
    assert search_docs(library, "notes", "bravo") == [("b.pdf", 1)]

    write_pdf(root / "notes" / "a.pdf", ["alpha rewritten", "with a second page"])
    os.utime(root / "notes" / "a.pdf", ns=(1, 1))
    library.refresh()
    assert search_docs(library, "notes", "original") == []
    assert search_docs(library, "notes", "rewritten") == [("a.pdf", 1)]

    (root / "notes" / "b.pdf").unlink()
    library.refresh()
    assert search_docs(library, "notes", "bravo") == []
    assert [d["document"] for d in notes.documents()] == ["a.pdf"]


def test_new_collection_folder_appears_on_refresh(root, make_library):
    library = make_library()
    library.refresh()
    assert library.collections() == []

    write_pdf(root / "fresh" / "doc.pdf", ["brand new collection"])
    library.refresh()

    assert search_docs(library, "fresh", "brand") == [("doc.pdf", 1)]


def test_restart_reuses_cached_text(root, make_library, monkeypatch):
    write_pdf(root / "c" / "a.pdf", ["cached words"])
    write_pdf(root / "c" / "copy.pdf", ["different file"])
    make_library().sync_all()

    calls = []
    original = library_module.extract_pages
    monkeypatch.setattr(library_module, "extract_pages", lambda path: calls.append(path) or original(path))
    restarted = make_library()
    restarted.sync_all()

    assert calls == []
    assert search_docs(restarted, "c", "cached") == [("a.pdf", 1)]


def test_renamed_file_is_not_extracted_again(root, make_library, monkeypatch):
    write_pdf(root / "c" / "before.pdf", ["renamed content"])
    library = make_library()
    library.sync_all()

    calls = []
    monkeypatch.setattr(library_module, "extract_pages", lambda path: calls.append(path) or [])
    (root / "c" / "before.pdf").rename(root / "c" / "after.pdf")
    library.refresh()

    assert calls == []
    assert search_docs(library, "c", "renamed") == [("after.pdf", 1)]


def test_files_over_the_size_limit_are_skipped_until_the_limit_allows_them(root, make_library):
    write_pdf(root / "big" / "large.pdf", ["large file text " * 50])
    small_limit = make_library(max_file_size_mb=0.0001)
    small_limit.sync_all()
    big = small_limit.get("big")

    assert big.documents()[0]["status"] == "too_large"
    assert "MB limit" in big.documents()[0]["note"]
    assert big.summary()["skipped_documents"] == 1
    with pytest.raises(LookupFailed, match="could not be indexed"):
        big.pages("large.pdf")

    larger_limit = make_library()
    larger_limit.sync_all()
    assert search_docs(larger_limit, "big", "large") == [("large.pdf", 1)]


def test_unreadable_pdf_is_reported_and_others_still_index(root, make_library):
    (root / "mixed").mkdir()
    (root / "mixed" / "broken.pdf").write_bytes(b"not really a pdf")
    write_pdf(root / "mixed" / "fine.pdf", ["readable content"])
    library = make_library()
    library.sync_all()
    mixed = library.get("mixed")

    statuses = {d["document"]: d["status"] for d in mixed.documents()}
    assert statuses == {"broken.pdf": "error", "fine.pdf": "ok"}
    assert search_docs(library, "mixed", "readable") == [("fine.pdf", 1)]


def test_pdf_without_text_gets_a_scanned_note(root, make_library):
    write_pdf(root / "scans" / "image-only.pdf", [""])
    library = make_library()
    library.sync_all()

    assert library.get("scans").documents()[0]["note"].startswith("No extractable text")


def test_invalid_collection_file_is_ignored(root, make_library):
    write_pdf(root / "c" / "a.pdf", ["text"])
    (root / "c" / "collection.json").write_text("{not json", encoding="utf-8")
    library = make_library()
    library.sync_all()

    assert library.get("c").description == ""


def test_unknown_collection_lists_the_available_ones(root, make_library):
    (root / "alpha").mkdir()
    library = make_library()
    library.refresh()

    with pytest.raises(LookupFailed, match="Available collections: alpha"):
        library.get("beta")
