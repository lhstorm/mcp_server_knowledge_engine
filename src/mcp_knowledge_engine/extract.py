import logging
import re
import threading
from pathlib import Path
from typing import Any

from pypdf import PdfReader

logger = logging.getLogger(__name__)

EXTRACTORS = ("auto", "pypdf", "docling")

# Signs that pypdf mangled a page; thresholds set on the benchmark corpus, where they flag about 3% of pages as
# damaged (lost spaces, glyph names) and 18% as tables or charts.
_LONG_RUN = re.compile(r"[A-Za-z]{25,}")
_GLYPH_CODE = re.compile(r"/[A-Za-z]_[A-Za-z]|\(cid:\d+\)")
_NUMBER = re.compile(r"^[-+±−]?[\d.,%]+[×x]?$")
_DAMAGE_PER_1000_WORDS = 5
_TABLE_LINES = 4

_docling_converter: Any = None
_docling_lock = threading.Lock()


def docling_available() -> bool:
    try:
        import docling  # noqa: F401
    except ImportError:
        return False
    return True


def extract(path: Path, extractor: str = "pypdf", docling_models: Path | None = None) -> tuple[list[str], str]:
    """Return the text of each page and the document's title ("" if unknown).

    With "docling", a file Docling can't convert falls back to pypdf. `docling_models` points at models fetched
    by `download_docling_models`; without it Docling uses the Hugging Face cache.
    """
    if extractor == "auto":
        return _extract_auto(path, docling_models)
    if extractor == "docling":
        try:
            return _extract_docling(path, docling_models)
        except Exception as exc:
            logger.warning("Docling could not convert %s (%s); using pypdf for it", path.name, exc)
    return _extract_pypdf(path)


def _extract_pypdf(path: Path) -> tuple[list[str], str]:
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        try:
            pages.append(_normalize(page.extract_text() or ""))
        except Exception as exc:
            logger.warning("Could not extract page %d of %s: %s", number, path.name, exc)
            pages.append("")
    return pages, _metadata_title(reader)


def _extract_auto(path: Path, models: Path | None) -> tuple[list[str], str]:
    pages, title = _extract_pypdf(path)
    flagged = [number for number, text in enumerate(pages, start=1) if page_needs_docling(text)]
    if not flagged:
        return pages, title
    try:
        for first, last in _runs(flagged):
            converted, _ = _docling_pages(path, models, (first, last))
            for number in range(first, last + 1):
                if converted.get(number, "").strip():
                    pages[number - 1] = converted[number]
    except Exception as exc:
        logger.warning("Docling could not convert pages of %s (%s); keeping pypdf's text", path.name, exc)
        return pages, title
    logger.info("Used Docling for %d of %d pages of %s", len(flagged), len(pages), path.name)
    return pages, title


def page_needs_docling(text: str) -> bool:
    """True when pypdf's text for a page looks damaged (lost spaces, glyph names) or holds a table."""
    words = text.split()
    if len(words) < 20:
        return False
    damage = len(_LONG_RUN.findall(text)) + len(_GLYPH_CODE.findall(text))
    if damage * 1000 / len(words) > _DAMAGE_PER_1000_WORDS:
        return True
    numeric_lines = 0
    for line in text.split("\n"):
        tokens = line.split()
        numbers = sum(bool(_NUMBER.match(token)) for token in tokens)
        if numbers >= 3 and numbers >= 0.4 * len(tokens):
            numeric_lines += 1
    return numeric_lines >= _TABLE_LINES


def _runs(numbers: list[int]) -> list[tuple[int, int]]:
    runs: list[tuple[int, int]] = []
    for number in numbers:
        if runs and number == runs[-1][1] + 1:
            runs[-1] = (runs[-1][0], number)
        else:
            runs.append((number, number))
    return runs


def _extract_docling(path: Path, models: Path | None) -> tuple[list[str], str]:
    converted, title = _docling_pages(path, models, None)
    page_count = max(converted, default=0)
    pages = [converted.get(number, "") for number in range(1, page_count + 1)]
    return pages, title or _metadata_title(PdfReader(path))


def _docling_pages(path: Path, models: Path | None, page_range: tuple[int, int] | None) -> tuple[dict[int, str], str]:
    converter = _converter(models)
    result = converter.convert(path, page_range=page_range) if page_range else converter.convert(path)
    document = result.document
    lines: dict[int, list[str]] = {number: [] for number in document.pages}
    title = ""
    last_table = ""
    for item, _level in document.iterate_items():
        provenance = getattr(item, "prov", None)
        if not provenance:
            continue
        label = getattr(getattr(item, "label", ""), "value", "")
        if label == "picture":
            continue
        if label == "table":
            text = item.export_to_markdown(doc=document)
            last_table = text
        else:
            text = (getattr(item, "text", "") or "").strip()
        if not text or (label == "caption" and text in last_table):
            continue
        if label == "title" and not title:
            title = text
        lines.setdefault(provenance[0].page_no, []).append(text)
    return {number: "\n".join(page_lines) for number, page_lines in lines.items()}, title


def download_docling_models(target: Path) -> None:
    from docling.utils.model_downloader import download_models

    download_models(
        output_dir=target,
        with_layout=True,
        with_tableformer=True,
        with_form_field_classifier=False,
        with_code_formula=False,
        with_picture_classifier=False,
        with_rapidocr=False,
    )


def _converter(models: Path | None) -> Any:
    global _docling_converter
    with _docling_lock:
        if _docling_converter is None:
            from docling.datamodel.base_models import InputFormat
            from docling.datamodel.pipeline_options import PdfPipelineOptions
            from docling.document_converter import DocumentConverter, PdfFormatOption

            logger.info("Loading Docling (its layout and table models are downloaded on first use)")
            options = PdfPipelineOptions(do_ocr=False, do_table_structure=True)
            if models is not None and models.is_dir():
                options.artifacts_path = models
            _docling_converter = DocumentConverter(
                format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options)}
            )
        return _docling_converter


def _metadata_title(reader: PdfReader) -> str:
    try:
        return str((reader.metadata or {}).get("/Title") or "").strip()
    except Exception:
        return ""


def _normalize(text: str) -> str:
    lines = (" ".join(line.split()) for line in text.splitlines())
    return "\n".join(line for line in lines if line)
