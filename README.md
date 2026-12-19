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
- **Page-level results.** Search returns the best pages with a highlighted excerpt, so Claude can cite
  document and page.

## Install

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) (or any way to install a Python 3.11+
package).

Until the package is published to PyPI, run it straight from GitHub:

```bash
uvx --from git+https://github.com/lhstorm/mcp_server_knowledge_engine mcp-knowledge-engine --version
```

Once it is on PyPI this becomes `uvx mcp-knowledge-engine`.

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
| `search` | Best-matching pages across all collections, or one if `collection` is given, with highlighted excerpts |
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
| `--context-chars` | `KNOWLEDGE_CONTEXT_CHARS` | `300` | Length of search excerpts |
| `--max-results` | `KNOWLEDGE_MAX_RESULTS` | `5` | Default number of search results (callers can ask for up to 50) |
| `--max-document-chars` | `KNOWLEDGE_MAX_DOCUMENT_CHARS` | `20000` | Most characters `get_document` returns per call |
| `--log-level` | `KNOWLEDGE_LOG_LEVEL` | `INFO` | Log level; logs go to stderr |

¹ `~/Library/Caches/mcp-knowledge-engine` on macOS, `%LOCALAPPDATA%\mcp-knowledge-engine` on Windows,
`~/.cache/mcp-knowledge-engine` elsewhere.

## Commands

```bash
mcp-knowledge-engine --root ~/knowledge          # run the MCP server over stdio (what Claude launches)
mcp-knowledge-engine index --root ~/knowledge    # index everything now and print a summary
mcp-knowledge-engine claude-config --root ~/knowledge [--from-git | --docker]
```

Running `index` once before the first use isn't required, but it means Claude doesn't have to wait for a large
collection to be indexed.

## How indexing works

- **Text extraction.** Each PDF's text is extracted once with [pypdf](https://pypdf.readthedocs.io/) and cached
  under its SHA-256 hash. Renaming, moving or copying a PDF doesn't extract it again.
- **Change detection.** When a tool is called, the server checks the folders for added, changed or removed files,
  at most every 5 seconds. A file counts as changed when its size or modification time changes.
- **Background indexing.** Changes are indexed in a background thread. Small updates usually finish before the
  tool answers. During a large first-time index, results note which collections are still being indexed.
- **Ranking.** Search ranks pages with BM25 (a refined TF-IDF) and boosts pages where the query words appear
  close together.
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
- **Your files.** The root folder is mounted read-only.
- **Cache.** Extracted text lives in the `mcp-knowledge-engine-cache` volume, so restarts don't re-extract.
- **Settings.** Pass them with `-e`, for example `-e KNOWLEDGE_MAX_RESULTS=10`.

## Troubleshooting

- **A document doesn't show up.** Run `mcp-knowledge-engine index --root <folder>`. It lists every skipped
  document and why.
- **A search finds nothing in a PDF you can see.** The PDF is probably scanned. `list_documents` will say
  "No extractable text".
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
pytest
```

The code lives in `src/mcp_knowledge_engine/`:

| File | Responsibility |
|------|----------------|
| `cli.py` | Commands and settings |
| `library.py` | Collections, change detection, cache and background indexing |
| `index.py` | Search index and excerpts |
| `extract.py` | PDF text extraction |
| `server.py` | MCP tools |

## License

MIT. See [LICENSE](LICENSE).
