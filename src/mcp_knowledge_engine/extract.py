import logging
import threading
from pathlib import Path
from typing import Any

from pypdf import PdfReader

logger = logging.getLogger(__name__)

EXTRACTORS = ("pypdf", "docling")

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


def _extract_docling(path: Path, models: Path | None) -> tuple[list[str], str]:
    document = _converter(models).convert(path).document
    page_count = max(document.pages, default=0)
    pages: list[list[str]] = [[] for _ in range(page_count)]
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
        index = provenance[0].page_no - 1
        if 0 <= index < page_count:
            pages[index].append(text)
    if not title:
        title = _metadata_title(PdfReader(path))
    return ["\n".join(lines) for lines in pages], title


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
