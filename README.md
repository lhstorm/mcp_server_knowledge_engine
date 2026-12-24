# MCP Knowledge Engine

An [MCP](https://modelcontextprotocol.io/) server that turns folders of PDFs into searchable collections for Claude
and other MCP clients. Point it at one folder; every subfolder becomes a collection you can search, list and read.

```
~/knowledge/
├── legal/                  ← collection "legal"
│   ├── collection.json     ← optional description and keywords
│   ├── nda.pdf
│   └── contracts/2024/msa.pdf
└── research/               ← collection "research"
    └── attention.pdf
```

- **One install for any number of collections.** Add a collection by creating a folder.
- **No restarts.** New, changed and deleted PDFs are picked up the next time Claude uses a tool.
- **Your files stay read-only.** Extracted text and indexes live in a separate cache folder.
- **Finds answers worded differently from the question.** Search combines keyword matching with local models that
  match by meaning, then re-ranks the best candidates. Everything runs on your machine.
- **Citable results.** Each result is a passage with its document and page number.

## Install

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) (or any way to install a Python 3.11+
package).

Until the package is published to PyPI, run it straight from GitHub:

```bash
uvx --from git+https://github.com/lhstorm/mcp_server_knowledge_engine mcp-knowledge-engine --version
```

Once it is on PyPI this becomes `uvx mcp-knowledge-engine`.

The first time the server runs it downloads two small search models from Hugging Face, about 190 MB in total, into
its cache folder. To fetch them in advance, for example before going offline, run the `download-models` command
(see [Commands](#commands)). To skip the models entirely, use `--search-mode keyword`.

### Better extraction of tables and damaged PDFs (optional)

Install the `docling` extra to let the server use [Docling](https://github.com/docling-project/docling) on the pages
that need it: tables, and pages where ordinary extraction loses spaces or produces garbled characters. With uvx, add
`--with docling`:

```bash
uvx --with docling --from git+https://github.com/lhstorm/mcp_server_knowledge_engine mcp-knowledge-engine --version
```

Docling brings in PyTorch and its own layout and table models, so expect a download of several gigabytes and
slower first-time indexing. See [PDF extraction](#pdf-extraction).

## Connect it to Claude

### Claude Desktop

Print a ready-made config entry for your folder:

```bash
uvx --from git+https://github.com/lhstorm/mcp_server_knowledge_engine \
  mcp-knowledge-engine claude-config --root ~/knowledge --from-git
```

Paste the `knowledge-engine` entry into `mcpServers` in Claude Desktop's config file and restart Claude Desktop:

- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

The entry looks like this:

```json
{
  "mcpServers": {
    "knowledge-engine": {
      "command": "uvx",
      "args": [
        "--from", "git+https://github.com/lhstorm/mcp_server_knowledge_engine",
        "mcp-knowledge-engine", "--root", "/Users/you/knowledge"
      ]
    }
  }
}
```

### Claude Code

```bash
claude mcp add knowledge-engine -- uvx --from git+https://github.com/lhstorm/mcp_server_knowledge_engine \
  mcp-knowledge-engine --root ~/knowledge
```

### Docker

See [Running in Docker](#running-in-docker).

## Using it

Ask Claude things like:

- "What collections do I have?"
- "Search my legal collection for termination clauses."
- "What do my research papers say about attention heads? Cite the pages."
- "Read pages 3 to 5 of contracts/2024/msa.pdf."

The server provides four read-only tools:

| Tool | What it does |
|------|--------------|
| `list_collections` | Collections with description, document and page counts, and indexing status |
| `search` | Best-matching passages across all collections, or one if `collection` is given, with document, page and excerpt. Says so when nothing looks relevant |
| `list_documents` | Documents in a collection, with page counts and any problems (too large, unreadable, no text) |
| `get_document` | The text of a document or a page range; long documents are cut off with a note saying where to continue |

## Collections

- Every folder directly under the root is a collection named after the folder. PDFs in its subfolders are
  included and shown with their path, such as `contracts/2024/msa.pdf`.
- PDFs placed directly in the root form one more collection, named after the root folder.
- Files and folders whose names start with `.` are ignored.

### collection.json

Optional. It tells Claude what the collection contains and which terms matter most:

```json
{
  "description": "Contracts, agreements, case files and legal memos",
  "keywords": ["indemnity", "termination", "liability"]
}
```

Claude sees the `description` through `list_collections`, so a specific description helps it choose the right
collection. Query words that match `keywords` count 1.5 times as much when ranking. See [examples/](examples/) for
legal, medical, research and technical starting points.

## Settings

Every setting can be given as a command-line option or an environment variable.

| Option | Environment variable | Default | Meaning |
|--------|---------------------|---------|---------|
| `--root` | `KNOWLEDGE_ROOT` | (required) | Folder whose subfolders are the collections |
| `--cache-dir` | `KNOWLEDGE_CACHE_DIR` | OS cache folder¹ | Where extracted text and indexes are kept |
| `--max-file-size-mb` | `KNOWLEDGE_MAX_FILE_SIZE_MB` | `50` | PDFs larger than this are listed but skipped |
| `--context-chars` | `KNOWLEDGE_CONTEXT_CHARS` | `1000` | Length of search excerpts (about one whole passage) |
| `--max-results` | `KNOWLEDGE_MAX_RESULTS` | `5` | Default number of search results (callers can ask for up to 50) |
| `--max-document-chars` | `KNOWLEDGE_MAX_DOCUMENT_CHARS` | `20000` | Most characters `get_document` returns per call |
| `--extractor` | `KNOWLEDGE_EXTRACTOR` | `auto` | `auto`, `pypdf` or `docling`; see [PDF extraction](#pdf-extraction) |
| `--search-mode` | `KNOWLEDGE_SEARCH_MODE` | `auto` | `auto` or `hybrid`: keywords plus search by meaning; `keyword`: no models² |
| `--embedding-model` | `KNOWLEDGE_EMBEDDING_MODEL` | `BAAI/bge-small-en-v1.5` | Model for search by meaning (any [fastembed](https://qdrant.github.io/fastembed/) text model) |
| `--rerank-model` | `KNOWLEDGE_RERANK_MODEL` | `Xenova/ms-marco-MiniLM-L-12-v2` | Model that re-orders the top 20 results; `none` turns re-ranking off |
| `--model-dir` | `KNOWLEDGE_MODEL_DIR` | `<cache-dir>/models` | Where models are stored |
| `--log-level` | `KNOWLEDGE_LOG_LEVEL` | `INFO` | Log level; logs go to stderr |

¹ `~/Library/Caches/mcp-knowledge-engine` on macOS, `%LOCALAPPDATA%\mcp-knowledge-engine` on Windows,
`~/.cache/mcp-knowledge-engine` elsewhere.

² If a model can't be downloaded or loaded, the server logs an error and carries on with keyword search.

## Commands

```bash
mcp-knowledge-engine --root ~/knowledge          # run the MCP server over stdio (what Claude launches)
mcp-knowledge-engine index --root ~/knowledge    # index everything now and print a summary
mcp-knowledge-engine download-models             # fetch the search models now (honours --model-dir)
mcp-knowledge-engine claude-config --root ~/knowledge [--from-git | --docker]
```

Running `index` once before the first use isn't required, but it means Claude doesn't have to wait for a large
collection to be indexed.

## How search works

1. **Cleaning.** Extracted text is repaired before indexing:
   - ligatures such as "ﬁ" become ordinary letters;
   - words hyphenated across lines are rejoined;
   - letters split off by small caps or decorative first letters are put back;
   - headers, footers and page numbers repeated on most pages are removed.
2. **Passages.** Text is split along sentences into overlapping passages of about 150 words. A passage never
   crosses a page break, so every result cites one page. The document's title, taken from the PDF's metadata or
   from page 1, is attached to each passage. It's used for matching but not shown in the excerpt, so a passage
   that only says "we used a batch size of 128" can still be found by asking about "the diffusion model".
3. **Two rankings.**
   - **Keyword ranking:** BM25 with word stemming (so "terminate" matches "termination"), a boost when query
     words appear close together, a boost for passages containing a "quoted phrase" exactly, and `collection.json`
     keywords.
   - **Meaning ranking:** a local embedding model scores how close each passage's meaning is to the question.
4. **Fusion.** The two rankings are combined across all collections with reciprocal rank fusion.
5. **Re-ranking.** A small cross-encoder model reads the question together with each of the top 20 passages and
   re-orders them. When even the best passage scores as unrelated, the result carries a note saying the
   collections may not cover the question.
6. **Results.** The server keeps the best passage per page and at most 5 per document, then returns each with
   its document, page and an excerpt.

Search by meaning is added in a second background pass after keyword indexing. Keyword search therefore works
straight away, and `list_collections` reports progress until the second pass finishes. Passage vectors are
cached per PDF, like extracted text, so they're computed only once.

A search took about 1 second on the 4-core machine used for the benchmark, most of it re-ranking. With
`--rerank-model none` it takes under 0.1 seconds, at some cost in accuracy (see [Search quality](#search-quality)).

## PDF extraction

| `--extractor` | What it does | Speed |
|---|---|---|
| `auto` (default) | [pypdf](https://pypdf.readthedocs.io/) for every page, then Docling for pages that hold a table or whose text looks damaged (run-together words, raw PDF glyph names). Without the `docling` extra this is the same as `pypdf` | about 21% of pages go through Docling in the benchmark corpus |
| `pypdf` | pypdf only | fastest |
| `docling` | Docling for every page | about 2 seconds per page on a 4-core CPU |

Docling's tables become Markdown tables. A table is never merged with the surrounding text: long tables are split
between rows, and each piece repeats the caption and header row, so the numbers keep their column names.

If Docling fails on a file or a set of pages, pypdf's text is used for them. Text from each extractor is cached
separately, so switching extractors never mixes their output.

## How indexing works

- **Text extraction.** Each PDF's text is extracted once (see [PDF extraction](#pdf-extraction)) and cached under
  its SHA-256 hash. Renaming, moving or copying a PDF doesn't extract it again.
- **Change detection.** When a tool is called, the server checks the folders for added, changed or removed files,
  at most every 5 seconds. A file counts as changed when its size or modification time changes.
- **Background indexing.** Changes are indexed in a background thread. Small updates usually finish before the
  tool answers. During a large first-time index, results note which collections are still being indexed.
- **Scanned PDFs.** PDFs that contain only images have no text to extract. `list_documents` flags them; OCR isn't
  supported.

## Running in Docker

Build the image from this repository:

```bash
docker build -t mcp-knowledge-engine .
```

Then use this entry in Claude Desktop's `mcpServers`, replacing the path with your root folder:

```json
"knowledge-engine": {
  "command": "docker",
  "args": [
    "run", "-i", "--rm",
    "-v", "/Users/you/knowledge:/knowledge:ro",
    "-v", "mcp-knowledge-engine-cache:/cache",
    "mcp-knowledge-engine"
  ]
}
```

- **Startup.** The container starts when Claude starts it and stops when Claude quits. Don't run it with `-d`,
  because a stdio server with nothing attached exits immediately.
- **No network needed.** The search models are built into the image, so it also works with `--network none`.
- **Your files.** The root folder is mounted read-only.
- **Cache.** Extracted text lives in the `mcp-knowledge-engine-cache` volume, so restarts don't re-extract.
- **Settings.** Pass them with `-e`, for example `-e KNOWLEDGE_MAX_RESULTS=10`.

## Troubleshooting

- **A document doesn't show up.** Run `mcp-knowledge-engine index --root <folder>`. It lists every skipped
  document and why.
- **A search finds nothing in a PDF you can see.** The PDF is probably scanned. `list_documents` will say
  "No extractable text".
- **Results look like plain keyword matches.** Search by meaning is probably still being prepared
  (`list_collections` shows progress), or the models couldn't be downloaded. Check the log for "Search by meaning
  is unavailable", or run `download-models` to see the error.
- **The server doesn't appear in Claude Desktop.** Check that `uvx` (or `docker`) is on the PATH that Claude
  Desktop uses, or give its full path in `command`. Claude Desktop's MCP logs show the server's stderr output.
- **Start from scratch.** Delete the cache folder. Your PDFs are never modified.

## Migrating from 1.x

Version 2 replaces `server_config.json`, `manage_server.py`, `generate_mcp_config.py` and `convert_pdfs.py`.

1. Point `--root` at the folder that contains your PDF folder. The PDF folder becomes a collection, or point
   `--root` at the PDF folder itself to keep a single collection.
2. Move `domain_keywords` and `description` from `server_config.json` into a `collection.json` in that folder.
3. Delete the old `markdown/` folder inside your PDF folder. Otherwise it shows up as an empty collection.
4. Replace the old Claude Desktop entry with the output of `claude-config`.

Custom tool names are gone. The tools are always the four above, and collections tell them apart.

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest                                # fast tests, keyword mode only
KNOWLEDGE_TEST_MODELS=1 pytest        # also the tests that download and use the real models
```

The code lives in `src/mcp_knowledge_engine/`:

| File | Responsibility |
|------|----------------|
| `cli.py` | Commands and settings |
| `library.py` | Collections, change detection, caches, background indexing and the fused search |
| `text.py` | Text cleaning, titles and passages |
| `index.py` | Keyword index, tokenizer and excerpts |
| `vectors.py` | Embedding model, re-ranker and vector index |
| `extract.py` | PDF text extraction |
| `server.py` | MCP tools |

## Search quality

`eval/` holds a benchmark: 32 arXiv papers in five collections, and 114 questions written without reference to
the search engine. Each question comes with the page that answers it and a quote from that page. There are five
kinds of question:

- **keyword** (27): uses the paper's own terms;
- **paraphrase** (42): asks the same thing in different words;
- **vague** (27): asks without knowing the terminology;
- **table** (14): the answer is a value in a table;
- **layout** (4): the answer is on a page that ordinary extraction garbles.

```bash
python eval/download_corpus.py                   # once, about 70 MB from arXiv
python eval/evaluate.py --misses                 # current settings; lists the questions it gets wrong
python eval/evaluate.py --set search_mode=keyword --set rerank_model=   # compare another configuration
```

Results on the first 96 questions ("answer in excerpt" means the quoted answer appears in one of the top five
excerpts):

| Configuration | Answer page first | Answer page in top 5 | Right document in top 5 | Answer in excerpt |
|---|---|---|---|---|
| Version 2.0 (page-level keyword search) | 34% | 71% | 91% | – |
| Keyword only (`--search-mode keyword`) | 44% | 68% | 83% | 48% |
| Hybrid, no re-ranking (`--rerank-model none`) | 50% | 81% | 96% | – |
| **Default: hybrid with re-ranking** | **61%** | **91%** | **98%** | **62%** |

By question kind, the default puts the answer page in the top five for 100% of keyword questions, 90% of
paraphrases and 81% of vague questions. Version 2.0 managed 93%, 62% and 63%.

Extractors compared on all 114 questions, with default search settings:

| Extractor | Answer page first | Answer page in top 5 | Answer in excerpt | Table questions: in top 5 / in excerpt | Damaged-layout questions: in excerpt |
|---|---|---|---|---|---|
| `pypdf` | 64% | 91% | 61% | 93% / 57% | 25% |
| `docling` (every page) | 58% | 91% | 64% | 100% / 64% | 100% |
| **`auto` with Docling installed** | **64%** | **91%** | **63%** | **100% / 64%** | **100%** |

Automatic mode keeps pypdf's ranking and adds Docling's readable tables and repaired text where they matter.
The table and layout groups are small (14 and 4 questions), so treat their percentages as rough. Indexing the
780-page corpus took about 3 minutes with pypdf, 6–7 minutes with `auto` and 27 minutes with Docling on every page.

## License

MIT. See [LICENSE](LICENSE).
