import logging
from pathlib import Path

from pypdf import PdfReader

logger = logging.getLogger(__name__)


def extract(path: Path) -> tuple[list[str], str]:
    """Return the text of each page and the title from the PDF's metadata ("" if absent).

    A page that fails to extract becomes an empty string.
    """
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        try:
            pages.append(_normalize(page.extract_text() or ""))
        except Exception as exc:
            logger.warning("Could not extract page %d of %s: %s", number, path.name, exc)
            pages.append("")
    try:
        title = str((reader.metadata or {}).get("/Title") or "").strip()
    except Exception:
        title = ""
    return pages, title


def _normalize(text: str) -> str:
    lines = (" ".join(line.split()) for line in text.splitlines())
    return "\n".join(line for line in lines if line)
