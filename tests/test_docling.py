"""Extraction with Docling. Skipped unless Docling is installed and KNOWLEDGE_TEST_DOCLING=1 (it downloads models)."""

import os

import pytest
from fpdf import FPDF

from mcp_knowledge_engine import extract as extract_module
from mcp_knowledge_engine.extract import docling_available, extract
from mcp_knowledge_engine.text import clean_pages, document_title

pytestmark = pytest.mark.skipif(
    os.environ.get("KNOWLEDGE_TEST_DOCLING") != "1" or not docling_available(),
    reason="set KNOWLEDGE_TEST_DOCLING=1 with the docling extra installed",
)


def write_report(path):
    pdf = FPDF()
    pdf.set_font("helvetica", size=12)
    pdf.add_page()
    pdf.set_font("helvetica", style="B", size=18)
    pdf.cell(0, 12, "Quarterly Sales Report", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", size=12)
    pdf.multi_cell(0, 8, "Revenue grew in every region this quarter. The table below lists the totals.")
    with pdf.table() as table:
        for row in [("Region", "Revenue"), ("North", "120"), ("South", "95"), ("West", "143")]:
            cells = table.row()
            for value in row:
                cells.cell(value)
    pdf.add_page()
    pdf.multi_cell(0, 8, "Second page with closing remarks about the outlook.")
    pdf.output(str(path))


def test_docling_keeps_pages_title_and_table_structure(tmp_path):
    path = tmp_path / "report.pdf"
    write_report(path)

    pages, title = extract(path, "docling", tmp_path / "models")

    assert len(pages) == 2
    assert document_title(title, clean_pages(pages)) == "Quarterly Sales Report"
    assert "| North" in pages[0] and "120" in pages[0]
    assert "closing remarks" in pages[1]


def test_unreadable_file_falls_back_to_pypdf_error(tmp_path):
    broken = tmp_path / "broken.pdf"
    broken.write_bytes(b"not really a pdf")

    with pytest.raises(Exception):
        extract(broken, "docling")


def test_docling_failure_uses_pypdf_for_that_file(tmp_path, monkeypatch):
    path = tmp_path / "report.pdf"
    write_report(path)
    monkeypatch.setattr(extract_module, "_extract_docling", lambda *args: (_ for _ in ()).throw(RuntimeError("boom")))

    pages, _ = extract(path, "docling")

    assert len(pages) == 2 and "Revenue grew" in pages[0]
