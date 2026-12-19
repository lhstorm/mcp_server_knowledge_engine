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


def default_cache_dir() -> Path:
    if sys.platform == "win32" and os.environ.get("LOCALAPPDATA"):
        base = Path(os.environ["LOCALAPPDATA"])
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Caches"
    else:
        base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
    return base / "mcp-knowledge-engine"
