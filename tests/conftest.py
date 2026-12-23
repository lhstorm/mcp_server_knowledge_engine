import json
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from fpdf import FPDF

from mcp_knowledge_engine.library import Library
from mcp_knowledge_engine.settings import Settings


def write_pdf(path: Path, pages: list[str]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    pdf = FPDF()
    pdf.set_font("helvetica", size=12)
    for text in pages:
        pdf.add_page()
        if text:
            pdf.multi_cell(0, 8, text)
    pdf.output(str(path))
    return path


def write_collection_file(folder: Path, **fields: object) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "collection.json").write_text(json.dumps(fields), encoding="utf-8")


@pytest.fixture(autouse=True)
def keyword_search_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("KNOWLEDGE_SEARCH_MODE", "keyword")


@pytest.fixture
def root(tmp_path: Path) -> Path:
    path = tmp_path / "knowledge"
    path.mkdir()
    return path


@pytest.fixture
def make_library(tmp_path: Path, root: Path) -> Iterator[Callable[..., Library]]:
    libraries: list[Library] = []

    def factory(**overrides: object) -> Library:
        options = {
            "root": root,
            "cache_dir": tmp_path / "cache",
            "rescan_interval": 0.0,
            "wait_seconds": 30.0,
            "search_mode": "keyword",
        }
        options.update(overrides)
        library = Library(Settings(**options))
        libraries.append(library)
        return library

    yield factory
    for library in libraries:
        library.close()
