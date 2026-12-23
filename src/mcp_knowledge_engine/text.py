import re
import unicodedata
from collections import Counter
from dataclasses import dataclass

# Bump when cleaning or passage splitting changes, so cached passage vectors are rebuilt.
TEXT_VERSION = 1

_HYPHENATED = re.compile(r"(\w)-\n([a-z])")
_GLYPH_NAME = re.compile(r"/([A-Za-z])_([A-Za-z])")
_SPLIT_SMALL_CAPS = re.compile(r"\b([B-HJ-Z]) (?=[A-Z]{2,}\b)")
_SPLIT_DROP_CAP = re.compile(r"(?m)^([B-HJ-Z]) (?=[a-z]{2,})")
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
_DIGITS = re.compile(r"\d+")
_EDGE_LINES = 3


@dataclass(frozen=True)
class Passage:
    page_start: int
    page_end: int
    text: str


def clean_pages(pages: list[str] | tuple[str, ...]) -> list[str]:
    """Repair common PDF extraction damage and drop headers, footers and page numbers repeated on most pages."""
    pages = [_repair(page) for page in pages]
    lines = [page.split("\n") for page in pages]
    repeated = _repeated_edge_lines(lines)
    cleaned = []
    for page_lines in lines:
        long_page = len(page_lines) > 2 * _EDGE_LINES
        keep = []
        for index, line in enumerate(page_lines):
            near_edge = index < _EDGE_LINES or index >= len(page_lines) - _EDGE_LINES
            if near_edge and ((long_page and _edge_key(line) in repeated) or _is_page_number(line)):
                continue
            keep.append(line)
        cleaned.append("\n".join(keep))
    return cleaned


def _repair(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = _GLYPH_NAME.sub(r"\1\2", text)
    text = _HYPHENATED.sub(r"\1\2", text)
    text = _SPLIT_SMALL_CAPS.sub(r"\1", text)
    return _SPLIT_DROP_CAP.sub(r"\1", text)


def _repeated_edge_lines(lines: list[list[str]]) -> set[str]:
    if len(lines) < 4:
        return set()
    counts: Counter[str] = Counter()
    for page_lines in lines:
        if len(page_lines) <= 2 * _EDGE_LINES:
            continue
        edges = page_lines[:_EDGE_LINES] + page_lines[-_EDGE_LINES:]
        counts.update({_edge_key(line) for line in edges if line.strip()})
    threshold = max(3, int(0.4 * len(lines)))
    return {key for key, count in counts.items() if count >= threshold and len(key) > 1}


def _edge_key(line: str) -> str:
    return _DIGITS.sub("#", " ".join(line.lower().split()))


def _is_page_number(line: str) -> bool:
    stripped = line.strip().lower()
    return bool(re.fullmatch(r"(page\s+)?\d{1,4}(\s*(of|/)\s*\d{1,4})?|[ivxlc]{1,6}", stripped))


def make_passages(pages: list[str], words: int, overlap: int, cross_pages: bool = False) -> list[Passage]:
    """Pack sentences into passages of about `words` words, repeating about `overlap` words between neighbours.

    Unless `cross_pages` is set, a passage never spans a page break, so every result cites a single page.
    """
    sentences: list[tuple[int, list[str]]] = []
    for number, page in enumerate(pages, start=1):
        for sentence in _SENTENCE_END.split(" ".join(page.split())):
            tokens = sentence.split()
            for start in range(0, len(tokens), words):
                sentences.append((number, tokens[start : start + words]))

    passages: list[Passage] = []
    current: list[tuple[int, list[str]]] = []
    size = 0
    for sentence in sentences:
        if current and not cross_pages and sentence[0] != current[-1][0]:
            passages.append(_to_passage(current))
            current, size = [], 0
        if current and size + len(sentence[1]) > words:
            passages.append(_to_passage(current))
            carried: list[tuple[int, list[str]]] = []
            carried_size = 0
            for previous in reversed(current):
                if carried_size + len(previous[1]) > overlap:
                    break
                carried.insert(0, previous)
                carried_size += len(previous[1])
            current, size = carried, carried_size
        current.append(sentence)
        size += len(sentence[1])
    if current:
        passages.append(_to_passage(current))
    return passages


def _to_passage(sentences: list[tuple[int, list[str]]]) -> Passage:
    return Passage(
        page_start=sentences[0][0],
        page_end=sentences[-1][0],
        text=" ".join(word for _, tokens in sentences for word in tokens),
    )
