import logging
import threading
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

# Retrieval models expect an instruction in front of queries (and some in front of passages too).
_PREFIXES: dict[str, tuple[str, str]] = {
    "BAAI/bge-small-en-v1.5": ("Represent this sentence for searching relevant passages: ", ""),
    "BAAI/bge-base-en-v1.5": ("Represent this sentence for searching relevant passages: ", ""),
    "snowflake/snowflake-arctic-embed-xs": ("Represent this sentence for searching relevant passages: ", ""),
    "snowflake/snowflake-arctic-embed-s": ("Represent this sentence for searching relevant passages: ", ""),
    "snowflake/snowflake-arctic-embed-m": ("Represent this sentence for searching relevant passages: ", ""),
    "nomic-ai/nomic-embed-text-v1.5": ("search_query: ", "search_document: "),
    "nomic-ai/nomic-embed-text-v1.5-Q": ("search_query: ", "search_document: "),
}


def semantic_available() -> bool:
    try:
        import fastembed  # noqa: F401
        import numpy  # noqa: F401
    except ImportError:
        return False
    return True


class Embedder:
    """Wraps a local fastembed model, loaded on first use; vectors are L2-normalised float32."""

    def __init__(self, model_name: str, model_dir: Path) -> None:
        self.model_name = model_name
        self._model_dir = model_dir
        self._model: Any = None
        self._lock = threading.Lock()
        self._query_prefix, self._passage_prefix = _PREFIXES.get(model_name, ("", ""))

    def _load(self) -> Any:
        with self._lock:
            if self._model is None:
                from fastembed import TextEmbedding

                logger.info("Loading embedding model %s (downloaded on first use)", self.model_name)
                self._model = TextEmbedding(self.model_name, cache_dir=str(self._model_dir))
            return self._model

    def passages(self, texts: list[str]) -> Any:
        import numpy as np

        if not texts:
            return np.zeros((0, 0), dtype=np.float32)
        vectors = np.array(list(self._load().embed([self._passage_prefix + t for t in texts], batch_size=32)))
        return _normalize(vectors.astype(np.float32))

    def query(self, text: str) -> Any:
        import numpy as np

        vector = np.array(next(iter(self._load().embed([self._query_prefix + text]))), dtype=np.float32)
        return _normalize(vector[None, :])[0]


class Reranker:
    """Cross-encoder that rescores (query, passage) pairs; loaded on first use."""

    def __init__(self, model_name: str, model_dir: Path) -> None:
        self.model_name = model_name
        self._model_dir = model_dir
        self._model: Any = None
        self._lock = threading.Lock()

    def scores(self, query: str, texts: list[str]) -> list[float]:
        with self._lock:
            if self._model is None:
                from fastembed.rerank.cross_encoder import TextCrossEncoder

                logger.info("Loading re-ranking model %s", self.model_name)
                self._model = TextCrossEncoder(self.model_name, cache_dir=str(self._model_dir))
        return [float(score) for score in self._model.rerank(query, texts)]


class VectorIndex:
    """Passage vectors for one collection, searched by exact cosine similarity."""

    def __init__(self) -> None:
        self._documents: dict[str, Any] = {}
        self._matrix: Any = None
        self._keys: list[tuple[str, int]] = []

    def __contains__(self, doc_id: str) -> bool:
        return doc_id in self._documents

    def add_document(self, doc_id: str, vectors: Any) -> None:
        self._documents[doc_id] = vectors
        self._matrix = None

    def remove_document(self, doc_id: str) -> None:
        if self._documents.pop(doc_id, None) is not None:
            self._matrix = None

    def search(self, query_vector: Any, limit: int) -> list[tuple[str, int, float]]:
        import numpy as np

        if self._matrix is None:
            self._keys = [(doc_id, unit) for doc_id, vectors in self._documents.items() for unit in range(len(vectors))]
            populated = [vectors for vectors in self._documents.values() if len(vectors)]
            self._matrix = np.vstack(populated) if populated else np.zeros((0, len(query_vector)), dtype=np.float32)
        if not len(self._keys):
            return []
        similarities = self._matrix @ query_vector
        count = min(limit, len(similarities))
        best = np.argpartition(-similarities, count - 1)[:count]
        best = best[np.argsort(-similarities[best])]
        return [(*self._keys[i], float(similarities[i])) for i in best]


def _normalize(vectors: Any) -> Any:
    import numpy as np

    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / np.maximum(norms, 1e-12)
