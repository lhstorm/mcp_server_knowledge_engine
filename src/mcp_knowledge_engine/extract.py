import logging
from pathlib import Path

from pypdf import PdfReader

logger = logging.getLogger(__name__)


def extract_pages(path: Path) -> list[str]:
    """Return the text of each page; a page that fails to extract becomes an empty string."""
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        try:
            pages.append(_normalize(page.extract_text() or ""))
        except Exception as exc:
            logger.warning("Could not extract page %d of %s: %s", number, path.name, exc)
            pages.append("")
    return pages


def _normalize(text: str) -> str:
    lines = (" ".join(line.split()) for line in text.splitlines())
    return "\n".join(line for line in lines if line)
