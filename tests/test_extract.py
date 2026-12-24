from conftest import write_pdf

from mcp_knowledge_engine import extract as extract_module
from mcp_knowledge_engine.extract import extract, page_needs_docling

PROSE = "The model was trained for three days on a single machine and then evaluated on held out data. " * 4


def test_clean_prose_does_not_need_docling():
    assert not page_needs_docling(PROSE)


def test_lost_spaces_and_glyph_names_need_docling():
    run_together = PROSE + " Curiously,allfiveofthesecompanionshaveorbitaleccentricities " * 2
    glyphs = PROSE.replace("trained", "/f_ine-tuned") * 2

    assert page_needs_docling(run_together)
    assert page_needs_docling(glyphs)


def test_table_rows_need_docling():
    table = PROSE + "\n" + "\n".join(f"Row{n} 12.{n} 45.{n} 78.{n} 90.{n}" for n in range(5))

    assert page_needs_docling(table)


def test_short_pages_are_left_alone():
    assert not page_needs_docling("1 2 3 4\n5 6 7 8")


def test_auto_only_sends_flagged_pages_to_docling(tmp_path, monkeypatch):
    table = "\n".join(f"Row {n} 12.5 45.1 78.2 90.3" for n in range(6))
    path = write_pdf(tmp_path / "doc.pdf", [PROSE, PROSE + "\n" + table, PROSE])
    requested = []

    def fake_docling(path, models, page_range):
        requested.append(page_range)
        return {page_range[0]: "| Row | Value |\n|---|---|\n| 0 | 12.5 |"}, ""

    monkeypatch.setattr(extract_module, "_docling_pages", fake_docling)
    pages, _ = extract(path, "auto")

    assert requested == [(2, 2)]
    assert pages[1].startswith("| Row | Value |")
    assert pages[0].startswith("The model was trained")


def test_auto_keeps_pypdf_text_when_docling_fails(tmp_path, monkeypatch):
    table = "\n".join(f"Row {n} 12.5 45.1 78.2 90.3" for n in range(6))
    path = write_pdf(tmp_path / "doc.pdf", [PROSE + "\n" + table])

    def broken(*args):
        raise RuntimeError("boom")

    monkeypatch.setattr(extract_module, "_docling_pages", broken)
    pages, _ = extract(path, "auto")

    assert "Row 3" in pages[0]
