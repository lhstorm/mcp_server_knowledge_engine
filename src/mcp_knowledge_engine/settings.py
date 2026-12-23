import os
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    root: Path
    cache_dir: Path
    max_file_size_mb: float = 50
    context_chars: int = 300
    max_results: int = 5
    max_document_chars: int = 20_000
    rescan_interval: float = 5.0
    wait_seconds: float = 2.0
    search_mode: str = "auto"
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    rerank_model: str = ""
    model_dir: Path | None = None
    passage_words: int = 150
    passage_overlap: int = 30
    passage_cross_pages: bool = False
    max_per_document: int = 3
    rrf_k: int = 60
    keyword_weight: float = 1.0
    vector_weight: float = 1.0
    rerank_pool: int = 30


def default_cache_dir() -> Path:
    if sys.platform == "win32" and os.environ.get("LOCALAPPDATA"):
        base = Path(os.environ["LOCALAPPDATA"])
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Caches"
    else:
        base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
    return base / "mcp-knowledge-engine"
