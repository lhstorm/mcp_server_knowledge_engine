import hashlib
import json
import logging
import os
import re
import stat
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from .extract import docling_available, extract
from .index import Hit, KeywordIndex, make_excerpt, query_terms, tokenize
from .settings import Settings
from .text import TEXT_VERSION, Passage, clean_pages, document_title, make_passages
from .vectors import Embedder, Reranker, VectorIndex, semantic_available

logger = logging.getLogger(__name__)

MANIFEST_VERSION = 1
# Re-ranker logit below which the best passage is very likely unrelated; set from benchmark and off-topic queries.
WEAK_MATCH_SCORE = -5.0
COLLECTION_FILE = "collection.json"
_SAVE_EVERY = 20


class LookupFailed(Exception):
    """A collection, document or page the caller asked for does not exist; the message is shown to the user."""


@dataclass
class DocumentRecord:
    size: int
    mtime_ns: int
    status: str  # "ok", "too_large" or "error"
    sha256: str | None = None
    pages: int = 0
    text_chars: int = 0
    error: str | None = None


class TextStore:
    """Extracted page text, keyed by the PDF's SHA-256 so renamed or duplicated files are never re-extracted."""

    def __init__(self, directory: Path) -> None:
        self._directory = directory
        self._read = lru_cache(maxsize=64)(self._read_file)

    def load(self, sha256: str) -> tuple[str, ...]:
        return self._read(sha256)[0]

    def has(self, sha256: str) -> bool:
        return self._path(sha256).is_file()

    def save(self, sha256: str, pages: list[str], title: str = "") -> None:
        _write_json(self._path(sha256), {"pages": pages, "title": title})

    def title(self, sha256: str) -> str:
        return self._read(sha256)[1]

    def _read_file(self, sha256: str) -> tuple[tuple[str, ...], str]:
        data = json.loads(self._path(sha256).read_text(encoding="utf-8"))
        return tuple(data["pages"]), data.get("title", "")

    def _path(self, sha256: str) -> Path:
        return self._directory / sha256[:2] / f"{sha256}.json"


class VectorStore:
    """Passage vectors per PDF hash, stored as .npy files for one model and passage configuration."""

    def __init__(self, directory: Path) -> None:
        self._directory = directory

    def load(self, sha256: str) -> Any:
        import numpy as np

        try:
            return np.load(self._path(sha256), allow_pickle=False)
        except (OSError, ValueError):
            return None

    def save(self, sha256: str, vectors: Any) -> None:
        import numpy as np

        path = self._path(sha256)
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(f".{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
        with open(temporary, "wb") as handle:
            np.save(handle, vectors, allow_pickle=False)
        os.replace(temporary, path)

    def _path(self, sha256: str) -> Path:
        return self._directory / sha256[:2] / f"{sha256}.npy"


class Engine:
    """Shared services for every collection: caches, the indexing thread, and the optional models."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.extractor = settings.extractor
        if self.extractor != "pypdf" and not docling_available():
            if self.extractor == "docling":
                logger.warning("Docling is not installed (pip install 'mcp-knowledge-engine[docling]'); using pypdf")
            self.extractor = "pypdf"
        self.store = TextStore(settings.cache_dir / ("text" if self.extractor == "pypdf" else f"text-{self.extractor}"))
        self.executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="indexer")
        self.stopping = threading.Event()
        self.passages = lru_cache(maxsize=128)(self._build_passages)

        wanted = settings.search_mode != "keyword"
        available = semantic_available()
        if settings.search_mode == "hybrid" and not available:
            logger.warning(
                "Search by meaning is unavailable because fastembed or numpy could not be imported "
                "(is the install broken?); falling back to keyword search only"
            )
        self.model_dir = model_dir = settings.model_dir or settings.cache_dir / "models"
        self.embedder = Embedder(settings.embedding_model, model_dir) if wanted and available else None
        self.reranker = Reranker(settings.rerank_model, model_dir) if self.embedder and settings.rerank_model else None
        flags = ("x" if settings.passage_cross_pages else "") + ("c" if settings.passage_context else "")
        flags += "" if self.extractor == "pypdf" else f"-{self.extractor}"
        variant = f"p{settings.passage_words}-{settings.passage_overlap}{flags}-t{TEXT_VERSION}"
        self.vectors = VectorStore(settings.cache_dir / "vectors" / _slug(settings.embedding_model) / variant)

    def disable_semantic(self, reason: object) -> None:
        if self.embedder is not None:
            logger.error("Search by meaning is unavailable (%s); using keyword search only", reason)
            self.embedder = None
            self.reranker = None

    def _build_passages(self, sha256: str) -> tuple[Passage, ...]:
        pages = clean_pages(self.store.load(sha256))
        settings = self.settings
        context = document_title(self.store.title(sha256), pages) if settings.passage_context else ""
        return tuple(
            make_passages(
                pages, settings.passage_words, settings.passage_overlap, settings.passage_cross_pages, context
            )
        )


class Collection:
    def __init__(self, name: str, path: Path, recursive: bool, engine: Engine) -> None:
        self.name = name
        self.path = path
        self.recursive = recursive
        self._engine = engine
        self._settings = engine.settings
        self._store = engine.store
        key = hashlib.sha256(f"{path.resolve()}|{recursive}".encode()).hexdigest()[:12]
        self._manifest_path = self._settings.cache_dir / "collections" / f"{_slug(name)}-{key}" / "manifest.json"
        self.description = ""
        self._boosted_terms: frozenset[str] = frozenset()
        self._read_collection_file()

        self._lock = threading.Lock()
        self._index = KeywordIndex()
        self._vectors = VectorIndex() if engine.embedder else None
        self._records = self._load_manifest()
        self._indexed: set[str] = set()
        self._running = False
        self._dirty = False
        self._idle = threading.Event()
        self._idle.set()
        self._progress = (0, 0)
        self._embed_progress = (0, 0)

    def request_sync(self) -> None:
        with self._lock:
            if self._running:
                self._dirty = True
                return
            self._running = True
            self._idle.clear()
        self._engine.executor.submit(self._run)

    def wait_idle(self, timeout: float | None) -> bool:
        return self._idle.wait(timeout)

    @property
    def indexing(self) -> bool:
        with self._lock:
            return self._running and self._progress[0] < self._progress[1]

    @property
    def embedding(self) -> bool:
        with self._lock:
            return self._running and self._embed_progress[0] < self._embed_progress[1]

    def summary(self) -> dict[str, Any]:
        with self._lock:
            records = list(self._records.values())
            done, total = self._progress
            embedded, to_embed = self._embed_progress
            running = self._running
        if running and done < total:
            status = f"indexing ({done}/{total} files)"
        elif running and embedded < to_embed and self._engine.embedder:
            status = f"ready for keyword search; adding search by meaning ({embedded}/{to_embed} documents)"
        else:
            status = "ready"
        summary: dict[str, Any] = {
            "name": self.name,
            "description": self.description,
            "documents": sum(1 for r in records if r.status == "ok"),
            "pages": sum(r.pages for r in records if r.status == "ok"),
            "status": status,
        }
        skipped = sum(1 for r in records if r.status != "ok")
        if skipped:
            summary["skipped_documents"] = skipped
        return summary

    def documents(self) -> list[dict[str, Any]]:
        with self._lock:
            records = sorted(self._records.items())
        listing = []
        for doc_id, record in records:
            entry: dict[str, Any] = {
                "document": doc_id,
                "pages": record.pages,
                "size_mb": round(record.size / 1_000_000, 2),
                "status": record.status,
            }
            if record.error:
                entry["note"] = record.error
            elif record.text_chars == 0:
                entry["note"] = "No extractable text; this may be a scanned PDF."
            listing.append(entry)
        return listing

    def keyword_hits(self, query: str, limit: int) -> list[Hit]:
        with self._lock:
            return self._index.search(query, limit, self._boosted_terms)

    def vector_hits(self, query_vector: Any, limit: int) -> list[tuple[str, int, float]]:
        if self._vectors is None:
            return []
        with self._lock:
            return self._vectors.search(query_vector, limit)

    def passage(self, doc_id: str, unit: int) -> Passage | None:
        with self._lock:
            record = self._records.get(doc_id)
        if record is None or record.sha256 is None or record.status != "ok":
            return None
        passages = self._engine.passages(record.sha256)
        return passages[unit] if unit < len(passages) else None

    def resolve_document(self, name: str) -> str:
        with self._lock:
            doc_ids = list(self._records)
        if name in doc_ids:
            return name
        wanted = name.strip().casefold()
        keys = (
            lambda d: d.casefold(),
            lambda d: d.rsplit("/", 1)[-1].casefold(),
            lambda d: d.rsplit("/", 1)[-1].casefold().removesuffix(".pdf"),
        )
        for key in keys:
            matches = [d for d in doc_ids if key(d) == wanted]
            if len(matches) == 1:
                return matches[0]
            if len(matches) > 1:
                raise LookupFailed(
                    f"'{name}' matches several documents in '{self.name}': {', '.join(sorted(matches))}. "
                    "Use the full path shown by list_documents."
                )
        raise LookupFailed(f"No document '{name}' in collection '{self.name}'. Use list_documents to see what's there.")

    def pages(self, doc_id: str) -> tuple[str, ...]:
        with self._lock:
            record = self._records.get(doc_id)
        if record is None:
            raise LookupFailed(f"No document '{doc_id}' in collection '{self.name}'.")
        if record.status != "ok" or record.sha256 is None:
            raise LookupFailed(f"'{doc_id}' could not be indexed: {record.error}")
        return self._store.load(record.sha256)

    def _run(self) -> None:
        while True:
            try:
                self._sync()
            except Exception:
                logger.exception("Indexing collection '%s' failed", self.name)
            with self._lock:
                if not self._dirty or self._engine.stopping.is_set():
                    self._running = False
                    self._idle.set()
                    return
                self._dirty = False

    def _sync(self) -> None:
        self._read_collection_file()
        files = self._scan()
        with self._lock:
            removed = [doc_id for doc_id in self._records if doc_id not in files]
            for doc_id in removed:
                self._index.remove_document(doc_id)
                if self._vectors is not None:
                    self._vectors.remove_document(doc_id)
                del self._records[doc_id]
                self._indexed.discard(doc_id)
            todo = [doc_id for doc_id, (_, st) in files.items() if self._needs_work(doc_id, st)]
            self._progress = (0, len(todo))
        if todo:
            logger.info("Collection '%s': indexing %d file(s)", self.name, len(todo))

        for count, doc_id in enumerate(todo, start=1):
            if self._engine.stopping.is_set():
                break
            path, st = files[doc_id]
            record, _ = self._prepare(doc_id, path, st)
            passages = self._engine.passages(record.sha256) if record.status == "ok" and record.sha256 else ()
            with self._lock:
                self._index.add_document(doc_id, [passage.indexed_text for passage in passages])
                if self._vectors is not None:
                    self._vectors.remove_document(doc_id)
                self._records[doc_id] = record
                self._indexed.add(doc_id)
                self._progress = (count, len(todo))
            if count % _SAVE_EVERY == 0:
                self._save_manifest()

        if todo or removed:
            self._save_manifest()
        self._embed_missing()

    def _embed_missing(self) -> None:
        if self._vectors is None or self._engine.embedder is None:
            return
        with self._lock:
            pending = [
                (doc_id, record.sha256)
                for doc_id, record in self._records.items()
                if record.status == "ok" and record.sha256 and doc_id not in self._vectors
            ]
            self._embed_progress = (0, len(pending))
        if pending:
            logger.info("Collection '%s': adding search by meaning for %d document(s)", self.name, len(pending))
        for count, (doc_id, sha256) in enumerate(pending, start=1):
            embedder = self._engine.embedder
            if self._engine.stopping.is_set() or embedder is None:
                break
            vectors = self._engine.vectors.load(sha256)
            if vectors is None:
                try:
                    passages = self._engine.passages(sha256)
                    vectors = embedder.passages([passage.indexed_text for passage in passages])
                except Exception as exc:
                    self._engine.disable_semantic(exc)
                    break
                self._engine.vectors.save(sha256, vectors)
            with self._lock:
                record = self._records.get(doc_id)
                if record is not None and record.sha256 == sha256:
                    self._vectors.add_document(doc_id, vectors)
                self._embed_progress = (count, len(pending))

    def _needs_work(self, doc_id: str, st: os.stat_result) -> bool:
        record = self._records.get(doc_id)
        if record is None or record.size != st.st_size or record.mtime_ns != st.st_mtime_ns:
            return True
        if record.status == "too_large":
            return st.st_size <= self._size_limit
        return doc_id not in self._indexed

    def _prepare(self, doc_id: str, path: Path, st: os.stat_result) -> tuple[DocumentRecord, tuple[str, ...]]:
        previous = self._records.get(doc_id)
        if previous and previous.size == st.st_size and previous.mtime_ns == st.st_mtime_ns:
            if previous.status == "error":
                return previous, ()
            if previous.status == "ok" and previous.sha256 and self._store.has(previous.sha256):
                return previous, self._store.load(previous.sha256)

        if st.st_size > self._size_limit:
            limit = f"{self._settings.max_file_size_mb:g}"
            return DocumentRecord(st.st_size, st.st_mtime_ns, "too_large", error=f"Larger than the {limit} MB limit."), ()
        try:
            sha256 = _sha256(path)
        except OSError as exc:
            return DocumentRecord(st.st_size, st.st_mtime_ns, "error", error=f"Could not read file: {exc}"), ()

        if not self._store.has(sha256):
            logger.info("Extracting text from %s/%s", self.name, doc_id)
            try:
                extracted, title = extract(path, self._engine.extractor, self._engine.model_dir / "docling")
            except Exception as exc:
                logger.warning("Could not read %s/%s: %s", self.name, doc_id, exc)
                return (
                    DocumentRecord(st.st_size, st.st_mtime_ns, "error", sha256=sha256, error=f"Could not read PDF: {exc}"),
                    (),
                )
            self._store.save(sha256, extracted, title)
        pages = self._store.load(sha256)
        record = DocumentRecord(st.st_size, st.st_mtime_ns, "ok", sha256, len(pages), sum(map(len, pages)))
        return record, pages

    @property
    def _size_limit(self) -> float:
        return self._settings.max_file_size_mb * 1024 * 1024

    def _scan(self) -> dict[str, tuple[Path, os.stat_result]]:
        found: dict[str, tuple[Path, os.stat_result]] = {}
        if not self.path.is_dir():
            return found
        if self.recursive:
            walker = os.walk(self.path)
        else:
            walker = iter([(str(self.path), [], os.listdir(self.path))])
        for directory, subdirectories, filenames in walker:
            subdirectories[:] = sorted(d for d in subdirectories if not d.startswith("."))
            for filename in filenames:
                if filename.startswith(".") or not filename.lower().endswith(".pdf"):
                    continue
                path = Path(directory, filename)
                try:
                    st = path.stat()
                except OSError:
                    continue
                if stat.S_ISREG(st.st_mode):
                    found[path.relative_to(self.path).as_posix()] = (path, st)
        return found

    def _read_collection_file(self) -> None:
        path = self.path / COLLECTION_FILE
        description, keywords = "", []
        if path.is_file():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(data, dict):
                    raise ValueError("expected a JSON object")
                description = data.get("description", "")
                keywords = data.get("keywords", [])
                if not isinstance(description, str) or not all(isinstance(k, str) for k in keywords):
                    raise ValueError('"description" must be a string and "keywords" a list of strings')
            except (OSError, ValueError) as exc:
                logger.warning("Ignoring %s: %s", path, exc)
                description, keywords = "", []
        self.description = description
        self._boosted_terms = frozenset(term for keyword in keywords for term in tokenize(keyword))

    def _load_manifest(self) -> dict[str, DocumentRecord]:
        try:
            data = json.loads(self._manifest_path.read_text(encoding="utf-8"))
            if data.get("version") != MANIFEST_VERSION:
                return {}
            return {doc_id: DocumentRecord(**fields) for doc_id, fields in data["documents"].items()}
        except FileNotFoundError:
            return {}
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            logger.warning("Rebuilding unreadable index manifest %s: %s", self._manifest_path, exc)
            return {}

    def _save_manifest(self) -> None:
        with self._lock:
            documents = {doc_id: asdict(record) for doc_id, record in self._records.items()}
        _write_json(self._manifest_path, {"version": MANIFEST_VERSION, "collection": str(self.path), "documents": documents})


class Library:
    """All collections under the root folder: one per subfolder, plus one for PDFs placed directly in the root."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._engine = Engine(settings)
        self._collections: dict[str, Collection] = {}
        self._lock = threading.Lock()
        self._last_refresh: float | None = None

    def refresh(self, wait: bool = True) -> None:
        """Rescan for changes at most every `rescan_interval` seconds, waiting briefly for quick updates to finish."""
        with self._lock:
            now = time.monotonic()
            due = self._last_refresh is None or now - self._last_refresh >= self.settings.rescan_interval
            if due:
                self._last_refresh = now
                self._update_collections()
            collections = list(self._collections.values())
        if not due:
            return
        for collection in collections:
            collection.request_sync()
        if wait:
            deadline = time.monotonic() + self.settings.wait_seconds
            for collection in collections:
                collection.wait_idle(max(0.0, deadline - time.monotonic()))

    def sync_all(self) -> None:
        with self._lock:
            self._last_refresh = None
        self.refresh(wait=False)
        for collection in self.collections():
            collection.wait_idle(None)

    def collections(self) -> list[Collection]:
        with self._lock:
            return [self._collections[name] for name in sorted(self._collections, key=str.casefold)]

    @property
    def semantic(self) -> bool:
        return self._engine.embedder is not None

    def weak_match(self, results: list[dict[str, Any]]) -> bool:
        """True when the re-ranker judged even the best result unrelated to the query."""
        return self._engine.reranker is not None and bool(results) and results[0]["score"] < WEAK_MATCH_SCORE

    def search(self, query: str, collections: list[Collection], limit: int) -> list[dict[str, Any]]:
        """Rank passages across collections by fusing keyword and meaning-based rankings, then pick distinct pages."""
        settings = self.settings
        pool = max(50, 5 * limit)
        candidates: dict[tuple[str, str, int], tuple[Collection, str, int]] = {}
        fused: dict[tuple[str, str, int], float] = {}

        def add_ranking(ranking: list[tuple[float, Collection, str, int]], weight: float) -> None:
            ranking.sort(key=lambda item: item[0], reverse=True)
            for rank, (_, collection, doc_id, unit) in enumerate(ranking[:pool]):
                key = (collection.name, doc_id, unit)
                candidates[key] = (collection, doc_id, unit)
                fused[key] = fused.get(key, 0.0) + weight / (settings.rrf_k + rank + 1)

        add_ranking(
            [(hit.score, c, hit.doc_id, hit.unit) for c in collections for hit in c.keyword_hits(query, pool)],
            settings.keyword_weight,
        )
        embedder = self._engine.embedder
        if embedder is not None:
            try:
                query_vector = embedder.query(query)
            except Exception as exc:
                self._engine.disable_semantic(exc)
            else:
                add_ranking(
                    [(score, c, doc_id, unit) for c in collections for doc_id, unit, score in c.vector_hits(query_vector, pool)],
                    settings.vector_weight,
                )

        ordered = sorted(fused, key=fused.__getitem__, reverse=True)
        scores = dict(fused)
        reranker = self._engine.reranker
        if reranker is not None and ordered:
            head = [key for key in ordered[: settings.rerank_pool] if self._passage(candidates[key])]
            try:
                rescored = reranker.scores(query, [self._passage(candidates[key]).indexed_text for key in head])
            except Exception as exc:
                logger.error("Re-ranking is unavailable (%s); using the fused ranking", exc)
                self._engine.reranker = None
            else:
                scores.update(zip(head, rescored))
                head.sort(key=scores.__getitem__, reverse=True)
                ordered = head + [key for key in ordered if key not in set(head)]

        terms = set(query_terms(query))
        results: list[dict[str, Any]] = []
        seen_pages: set[tuple[str, str, int]] = set()
        per_document: Counter[tuple[str, str]] = Counter()
        for key in ordered:
            collection, doc_id, unit = candidates[key]
            passage = self._passage(candidates[key])
            if passage is None:
                continue
            page_key = (collection.name, doc_id, passage.page_start)
            if page_key in seen_pages or per_document[(collection.name, doc_id)] >= settings.max_per_document:
                continue
            seen_pages.add(page_key)
            per_document[(collection.name, doc_id)] += 1
            result: dict[str, Any] = {
                "collection": collection.name,
                "document": doc_id,
                "page": passage.page_start,
                "score": round(scores[key], 4),
                "excerpt": make_excerpt(passage.text, terms, settings.context_chars),
            }
            if passage.page_end != passage.page_start:
                result["end_page"] = passage.page_end
            results.append(result)
            if len(results) == limit:
                break
        return results

    @staticmethod
    def _passage(candidate: tuple[Collection, str, int]) -> Passage | None:
        collection, doc_id, unit = candidate
        return collection.passage(doc_id, unit)

    def get(self, name: str) -> Collection:
        with self._lock:
            collections = dict(self._collections)
        if name in collections:
            return collections[name]
        matches = [c for n, c in collections.items() if n.casefold() == name.strip().casefold()]
        if len(matches) == 1:
            return matches[0]
        available = ", ".join(sorted(collections, key=str.casefold)) or "none yet (add a folder of PDFs under the root)"
        raise LookupFailed(f"No collection named '{name}'. Available collections: {available}.")

    def close(self) -> None:
        self._engine.stopping.set()
        self._engine.executor.shutdown(wait=False, cancel_futures=True)

    def _update_collections(self) -> None:
        found = self._discover()
        for name, collection in list(self._collections.items()):
            if found.get(name) != (collection.path, collection.recursive):
                del self._collections[name]
        for name, (path, recursive) in found.items():
            if name not in self._collections:
                self._collections[name] = Collection(name, path, recursive, self._engine)

    def _discover(self) -> dict[str, tuple[Path, bool]]:
        root = self.settings.root
        try:
            entries = sorted(root.iterdir())
        except OSError as exc:
            logger.warning("Cannot read root folder %s: %s", root, exc)
            return {}
        found = {entry.name: (entry, True) for entry in entries if entry.is_dir() and not entry.name.startswith(".")}
        if any(e.is_file() and e.suffix.lower() == ".pdf" and not e.name.startswith(".") for e in entries):
            name = root.resolve().name or "documents"
            found[f"{name}-root" if name in found else name] = (root, False)
        return found


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40] or "collection"


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    os.replace(temporary, path)
