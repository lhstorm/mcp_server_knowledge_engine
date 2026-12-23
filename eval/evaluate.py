"""Measure search quality on the benchmark questions.

Usage:
  python eval/download_corpus.py            # once
  python eval/evaluate.py [--label NAME] [--misses] [--set field=value ...]

`--set` overrides a Settings field (for example --set search_mode=keyword) so configurations can be compared.
Results are appended to eval/results.jsonl.
"""

import argparse
import dataclasses
import json
import statistics
import sys
import time
from pathlib import Path

from mcp_knowledge_engine.index import tokenize
from mcp_knowledge_engine.library import Library
from mcp_knowledge_engine.settings import Settings

HERE = Path(__file__).resolve().parent
DEPTH = 10


def load_questions() -> list[dict]:
    return json.loads((HERE / "questions.json").read_text(encoding="utf-8"))


def result_pages(result: dict) -> set[int]:
    return set(range(result["page"], result.get("end_page", result["page"]) + 1))


def first_rank(results: list[dict], answers: list[dict], page_level: bool) -> int | None:
    for rank, result in enumerate(results, start=1):
        key = f"{result['collection']}/{result['document']}"
        for answer in answers:
            if answer["document"] != key:
                continue
            if not page_level or result_pages(result) & set(answer["pages"]):
                return rank
    return None


def excerpt_answers(results: list[dict], evidence: str) -> bool:
    """True if one of the top five excerpts contains at least 80% of the evidence quote's words."""
    wanted = set(tokenize(evidence))
    if not wanted:
        return False
    return any(len(wanted & set(tokenize(r["excerpt"]))) >= 0.8 * len(wanted) for r in results[:5])


def summarize(rows: list[dict]) -> dict:
    count = len(rows)
    return {
        "n": count,
        "hit@1": sum(r["rank"] == 1 for r in rows) / count,
        "hit@5": sum(r["rank"] is not None and r["rank"] <= 5 for r in rows) / count,
        "mrr": sum(1 / r["rank"] for r in rows if r["rank"]) / count,
        "doc@5": sum(r["doc_rank"] is not None and r["doc_rank"] <= 5 for r in rows) / count,
        "ans@5": sum(r["answered"] for r in rows) / count,
    }


def parse_overrides(pairs: list[str]) -> dict:
    fields = {f.name: f for f in dataclasses.fields(Settings)}
    overrides = {}
    for pair in pairs:
        name, _, raw = pair.partition("=")
        if name not in fields:
            sys.exit(f"unknown setting {name!r}; known: {', '.join(fields)}")
        default = fields[name].default
        if isinstance(default, bool):
            overrides[name] = raw.lower() in {"1", "true", "yes"}
        elif isinstance(default, (int, float)):
            overrides[name] = type(default)(raw)
        else:
            overrides[name] = raw
    return overrides


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=HERE / ".corpus")
    parser.add_argument("--cache-dir", type=Path, default=HERE / ".cache")
    parser.add_argument("--label", default="")
    parser.add_argument("--misses", action="store_true", help="list questions whose answer page is not in the top 5")
    parser.add_argument("--set", dest="overrides", action="append", default=[], metavar="FIELD=VALUE")
    args = parser.parse_args()

    overrides = parse_overrides(args.overrides)
    settings = Settings(root=args.root, cache_dir=args.cache_dir, rescan_interval=1e9, **overrides)
    library = Library(settings)
    started = time.perf_counter()
    library.sync_all()
    index_seconds = time.perf_counter() - started
    collections = library.collections()

    rows = []
    for question in load_questions():
        started = time.perf_counter()
        results = library.search(question["query"], collections, DEPTH)
        elapsed = time.perf_counter() - started
        rows.append(
            {
                "id": question["id"],
                "kind": question["kind"],
                "query": question["query"],
                "answers": question["answers"],
                "rank": first_rank(results, question["answers"], page_level=True),
                "doc_rank": first_rank(results, question["answers"], page_level=False),
                "answered": excerpt_answers(results, question["evidence"]),
                "seconds": elapsed,
                "top": [f"{r['collection']}/{r['document']} p{sorted(result_pages(r))[0]}" for r in results[:3]],
            }
        )
    library.close()

    report = {"label": args.label, "overrides": overrides, "overall": summarize(rows)}
    for kind in sorted({r["kind"] for r in rows}):
        report[kind] = summarize([r for r in rows if r["kind"] == kind])
    latencies = sorted(r["seconds"] for r in rows)
    report["latency_ms"] = {
        "p50": round(1000 * statistics.median(latencies), 1),
        "p95": round(1000 * latencies[int(0.95 * (len(latencies) - 1))], 1),
    }
    report["index_seconds"] = round(index_seconds, 1)

    print(f"{'':<11}{'n':>4}{'hit@1':>8}{'hit@5':>8}{'MRR':>7}{'doc@5':>8}{'ans@5':>8}")
    for name in ["overall", *sorted({r['kind'] for r in rows})]:
        s = report[name]
        print(
            f"{name:<11}{s['n']:>4}{s['hit@1']:>8.2f}{s['hit@5']:>8.2f}{s['mrr']:>7.2f}{s['doc@5']:>8.2f}"
            f"{s['ans@5']:>8.2f}"
        )
    print(f"latency p50 {report['latency_ms']['p50']} ms, p95 {report['latency_ms']['p95']} ms; index {report['index_seconds']} s")

    if args.misses:
        for row in rows:
            if row["rank"] is None or row["rank"] > 5:
                wanted = ", ".join(f"{a['document']} p{a['pages']}" for a in row["answers"])
                print(f"\nMISS {row['id']} [{row['kind']}] rank={row['rank']} {row['query']}\n  want {wanted}\n  got  {row['top']}")

    with open(HERE / "results.jsonl", "a", encoding="utf-8") as handle:
        handle.write(json.dumps(report) + "\n")


if __name__ == "__main__":
    main()
