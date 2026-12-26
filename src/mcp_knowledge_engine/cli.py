import argparse
import json
import logging
import os
import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any, TypeVar

from . import __version__
from .extract import EXTRACTORS, docling_available, download_docling_models
from .settings import Settings, default_cache_dir

GIT_SOURCE = "git+https://github.com/lhstorm/mcp_server_knowledge_engine"
DOCKER_ROOT = "/knowledge"
DOCKER_CACHE_VOLUME = "mcp-knowledge-engine-cache"

_ENV = {
    "root": "KNOWLEDGE_ROOT",
    "cache_dir": "KNOWLEDGE_CACHE_DIR",
    "max_file_size_mb": "KNOWLEDGE_MAX_FILE_SIZE_MB",
    "context_chars": "KNOWLEDGE_CONTEXT_CHARS",
    "max_results": "KNOWLEDGE_MAX_RESULTS",
    "max_document_chars": "KNOWLEDGE_MAX_DOCUMENT_CHARS",
    "extractor": "KNOWLEDGE_EXTRACTOR",
    "search_mode": "KNOWLEDGE_SEARCH_MODE",
    "embedding_model": "KNOWLEDGE_EMBEDDING_MODEL",
    "rerank_model": "KNOWLEDGE_RERANK_MODEL",
    "model_dir": "KNOWLEDGE_MODEL_DIR",
    "log_level": "KNOWLEDGE_LOG_LEVEL",
}
_LOG_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR"]
_SEARCH_MODES = ["auto", "hybrid", "keyword"]
_DEFAULTS = Settings(root=Path("."), cache_dir=Path("."))
T = TypeVar("T")


def main(argv: Sequence[str] | None = None) -> None:
    args = _parser().parse_args(argv)
    command = args.command or "serve"
    if command == "claude-config":
        print(json.dumps(_claude_config(args), indent=2))
        return

    logging.basicConfig(
        stream=sys.stderr,
        level=_pick(args, "log_level", str.upper, "INFO"),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    if command == "download-models":
        _download_models(args)
        return
    settings = _settings(args)

    from .library import Library

    library = Library(settings)
    try:
        if command == "index":
            _index(library)
        else:
            from .server import build_server

            build_server(library).run("stdio")
    finally:
        library.close()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mcp-knowledge-engine",
        description="MCP server that makes folders of PDFs searchable. Each subfolder of --root is a collection.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    _add_options(parser, argparse_default=None)
    shared = argparse.ArgumentParser(add_help=False)
    _add_options(shared, argparse_default=argparse.SUPPRESS)

    commands = parser.add_subparsers(dest="command", metavar="COMMAND")
    commands.add_parser("serve", parents=[shared], help="run the MCP server over stdio (the default)")
    commands.add_parser("index", parents=[shared], help="index every collection now and print a summary")
    commands.add_parser(
        "download-models", parents=[shared], help="download the search models now, for offline use or Docker images"
    )
    config = commands.add_parser("claude-config", parents=[shared], help="print a Claude Desktop config entry")
    config.add_argument("--name", default="knowledge-engine", help="server name in the config (default: %(default)s)")
    install = config.add_mutually_exclusive_group()
    install.add_argument("--from-git", action="store_true", help="run from the GitHub repository instead of PyPI")
    install.add_argument("--docker", action="store_true", help="run the Docker image instead of uvx")
    config.add_argument("--image", default="mcp-knowledge-engine", help="Docker image (default: %(default)s)")
    return parser


def _add_options(parser: argparse.ArgumentParser, argparse_default: Any) -> None:
    def option(flag: str, **kwargs: Any) -> None:
        name = flag.removeprefix("--").replace("-", "_")
        kwargs["help"] = f"{kwargs['help']} (env {_ENV[name]})"
        parser.add_argument(flag, default=argparse_default, **kwargs)

    option("--root", type=Path, help="folder whose subfolders are the collections")
    option("--cache-dir", type=Path, help=f"where extracted text and indexes are kept (default {default_cache_dir()})")
    option("--max-file-size-mb", type=float, help="skip PDFs larger than this (default 50)")
    option("--context-chars", type=int, help="length of search excerpts (default 1000)")
    option("--max-results", type=int, help="default number of search results (default 5)")
    option("--max-document-chars", type=int, help="most characters get_document returns per call (default 20000)")
    option(
        "--extractor",
        type=_extractor,
        help="PDF text extraction: auto (pypdf, plus Docling for damaged or table pages when the docling extra is "
        "installed; the default), pypdf, or docling (every page, slowest)",
    )
    option(
        "--search-mode",
        type=_search_mode,
        help="auto (search by meaning when the model is available), hybrid, or keyword (no models; default auto)",
    )
    option("--embedding-model", help=f"fastembed model for search by meaning (default {_DEFAULTS.embedding_model})")
    option("--rerank-model", help=f"fastembed re-ranking model, or 'none' (default {_DEFAULTS.rerank_model})")
    option("--model-dir", type=Path, help="where models are stored (default <cache-dir>/models)")
    option("--log-level", type=str.upper, choices=_LOG_LEVELS, help="log level on stderr (default INFO)")


def _extractor(raw: str) -> str:
    value = raw.strip().lower()
    if value not in EXTRACTORS:
        raise argparse.ArgumentTypeError(f"must be one of {', '.join(EXTRACTORS)}")
    return value


def _search_mode(raw: str) -> str:
    value = raw.strip().lower()
    if value not in _SEARCH_MODES:
        raise argparse.ArgumentTypeError(f"must be one of {', '.join(_SEARCH_MODES)}")
    return value


def _pick(args: argparse.Namespace, name: str, convert: Callable[[str], T], default: T) -> T:
    value = getattr(args, name, None)
    if value is not None:
        return value
    raw = os.environ.get(_ENV[name], "").strip()
    if not raw:
        return default
    try:
        return convert(raw)
    except (ValueError, argparse.ArgumentTypeError):
        sys.exit(f"error: {_ENV[name]} has an invalid value: {raw!r}")


def _root(args: argparse.Namespace) -> Path:
    root = _pick(args, "root", Path, None)
    if root is None:
        sys.exit("error: set --root (or KNOWLEDGE_ROOT) to the folder that holds your collections")
    root = root.expanduser().resolve()
    if not root.is_dir():
        sys.exit(f"error: root folder {root} does not exist or is not a folder")
    return root


def _settings(args: argparse.Namespace) -> Settings:
    cache_dir = _pick(args, "cache_dir", Path, default_cache_dir()).expanduser().resolve()
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        sys.exit(f"error: cannot create cache folder {cache_dir}: {exc}")
    if not os.access(cache_dir, os.W_OK):
        sys.exit(f"error: cache folder {cache_dir} is not writable")

    settings = Settings(
        root=_root(args),
        cache_dir=cache_dir,
        max_file_size_mb=_pick(args, "max_file_size_mb", float, 50.0),
        context_chars=_pick(args, "context_chars", int, _DEFAULTS.context_chars),
        max_results=_pick(args, "max_results", int, 5),
        max_document_chars=_pick(args, "max_document_chars", int, 20_000),
        extractor=_pick(args, "extractor", _extractor, _DEFAULTS.extractor),
        search_mode=_pick(args, "search_mode", _search_mode, _DEFAULTS.search_mode),
        embedding_model=_pick(args, "embedding_model", str.strip, _DEFAULTS.embedding_model),
        rerank_model=_rerank_model(_pick(args, "rerank_model", str.strip, _DEFAULTS.rerank_model)),
        model_dir=_pick(args, "model_dir", Path, None),
    )
    for name in ("max_file_size_mb", "context_chars", "max_results", "max_document_chars"):
        if getattr(settings, name) <= 0:
            sys.exit(f"error: {name.replace('_', '-')} must be greater than zero")
    return settings


def _download_models(args: argparse.Namespace) -> None:
    from .vectors import Embedder, Reranker

    cache_dir = _pick(args, "cache_dir", Path, default_cache_dir()).expanduser()
    model_dir = _pick(args, "model_dir", Path, None) or cache_dir / "models"
    embedding = _pick(args, "embedding_model", str.strip, _DEFAULTS.embedding_model)
    rerank = _rerank_model(_pick(args, "rerank_model", str.strip, _DEFAULTS.rerank_model))
    Embedder(embedding, model_dir).query("warm up")
    print(f"Embedding model ready: {embedding}")
    if rerank:
        Reranker(rerank, model_dir).scores("warm up", ["warm up"])
        print(f"Re-ranking model ready: {rerank}")
    extractor = _pick(args, "extractor", _extractor, _DEFAULTS.extractor)
    if extractor == "docling" and not docling_available():
        sys.exit("error: --extractor docling needs the docling extra: pip install 'mcp-knowledge-engine[docling]'")
    if extractor != "pypdf" and docling_available():
        download_docling_models(model_dir / "docling")
        print("Docling layout and table models ready")
    print(f"Models are in {model_dir.resolve()}")


def _rerank_model(name: str) -> str:
    return "" if name.lower() in {"", "none", "off"} else name


def _index(library: Any) -> None:
    library.sync_all()
    collections = library.collections()
    if not collections:
        print(f"No collections found in {library.settings.root}. Add a folder of PDFs there.")
    for collection in collections:
        summary = collection.summary()
        line = f"{summary['name']}: {summary['documents']} documents, {summary['pages']} pages"
        print(line + (f", {summary['skipped_documents']} skipped" if "skipped_documents" in summary else ""))
        for document in collection.documents():
            if "note" in document:
                print(f"  {document['document']}: {document['note']}")


def _claude_config(args: argparse.Namespace) -> dict[str, Any]:
    root = str(_root(args))
    if args.docker:
        entry = {
            "command": "docker",
            "args": [
                "run", "-i", "--rm",
                "-v", f"{root}:{DOCKER_ROOT}:ro",
                "-v", f"{DOCKER_CACHE_VOLUME}:/cache",
                args.image,
            ],
        }
    else:
        source = ["--from", GIT_SOURCE] if args.from_git else []
        entry = {"command": "uvx", "args": [*source, "mcp-knowledge-engine", "--root", root]}
    return {"mcpServers": {args.name: entry}}
