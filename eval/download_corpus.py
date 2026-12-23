"""Download the benchmark corpus from arXiv into a knowledge root.

Usage: python eval/download_corpus.py [ROOT]   (default: eval/.corpus)

The first run pins each paper to its current version in corpus.json so page numbers stay stable.
"""

import json
import re
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus.json"
USER_AGENT = "mcp-knowledge-engine-benchmark/1.0"


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def latest_versions(ids: list[str]) -> dict[str, str]:
    feed = fetch(f"https://export.arxiv.org/api/query?id_list={','.join(ids)}&max_results={len(ids)}").decode()
    versions = {}
    for match in re.finditer(r"<id>http://arxiv.org/abs/([^<]+?)(v\d+)</id>", feed):
        versions[match.group(1)] = match.group(1) + match.group(2)
    return versions


def main(root: Path) -> None:
    corpus = json.loads(CORPUS.read_text())
    unpinned = [d["arxiv"] for d in corpus["documents"] if not re.search(r"v\d+$", d["arxiv"])]
    if unpinned:
        versions = latest_versions(unpinned)
        for document in corpus["documents"]:
            document["arxiv"] = versions.get(document["arxiv"], document["arxiv"])
        CORPUS.write_text(json.dumps(corpus, indent=2) + "\n")
        time.sleep(3)

    for document in corpus["documents"]:
        target = root / document["collection"] / document["file"]
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {document['arxiv']} -> {target.relative_to(root)}", file=sys.stderr)
        target.write_bytes(fetch(f"https://arxiv.org/pdf/{document['arxiv']}"))
        time.sleep(3)


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / ".corpus")
