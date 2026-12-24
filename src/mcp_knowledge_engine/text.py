import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, replace

# Bump when cleaning or passage splitting changes, so cached passage vectors are rebuilt.
TEXT_VERSION = 2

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
    context: str = ""

    @property
    def indexed_text(self) -> str:
        """The passage with its document context in front, as matched and embedded; excerpts use `text`."""
        return f"{self.context}\n{self.text}" if self.context else self.text


_TITLE_SKIP = re.compile(
    r"arxiv|https?:|www\.|@|©|copyright|journal|proceedings|conference|workshop|permission|preprint|"
    r"published|submitted|accepted|under review|volume|vol\.|issn|doi",
    re.IGNORECASE,
)
_TITLE_CONNECTORS = {"a", "an", "and", "by", "for", "from", "in", "of", "on", "the", "to", "via", "with"}
_PLACEHOLDER_TITLES = re.compile(r"^(untitled|microsoft word|document\d*|slide \d+)|\.(docx?|pdf|tex|pptx?)$", re.I)


def document_title(metadata_title: str, pages: list[str]) -> str:
    """A document's title: from PDF metadata when it looks real, otherwise the first title-like line of page 1."""
    title = " ".join(metadata_title.split())
    if len(title.split()) >= 2 and not _PLACEHOLDER_TITLES.search(title):
        return title[:200]
    if not pages:
        return ""
    lines = [line.strip() for line in pages[0].split("\n") if line.strip()][:10]
    for index, line in enumerate(lines):
        words = line.split()
        if not 2 <= len(words) <= 20 or _TITLE_SKIP.search(line):
            continue
        if line[0].islower() or line.endswith((".", ",", ";")):
            continue
        if sum(ch.isdigit() for ch in line) > 0.2 * len(line):
            continue
        following = lines[index + 1] if index + 1 < len(lines) else ""
        continues = words[-1].lower() in _TITLE_CONNECTORS or line.endswith((":", "-"))
        if following and (continues or following[0].islower()) and len(following.split()) <= 12:
            line = f"{line} {following}"
        return line[:200]
    return ""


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


def make_passages(
    pages: list[str], words: int, overlap: int, cross_pages: bool = False, context: str = ""
) -> list[Passage]:
    """Pack sentences into passages of about `words` words, repeating about `overlap` words between neighbours.

    Unless `cross_pages` is set, a passage never spans a page break, so every result cites a single page.
    """
    sentences: list[tuple[int, list[str]]] = []
    tables: dict[int, list[str]] = {}
    for number, page in enumerate(pages, start=1):
        for prose, table in _blocks(page):
            if table is not None:
                tables[len(sentences)] = _table_chunks(table, words)
                sentences.append((number, []))
                continue
            for sentence in _SENTENCE_END.split(" ".join(prose.split())):
                tokens = sentence.split()
                for start in range(0, len(tokens), words):
                    sentences.append((number, tokens[start : start + words]))

    passages: list[Passage] = []
    current: list[tuple[int, list[str]]] = []
    size = 0
    for position, sentence in enumerate(sentences):
        if position in tables:
            if current:
                passages.append(_to_passage(current))
                current, size = [], 0
            passages.extend(Passage(sentence[0], sentence[0], chunk) for chunk in tables[position])
            continue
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
    if context:
        passages = [replace(passage, context=context) for passage in passages]
    return passages


def _blocks(page: str) -> list[tuple[str, list[str] | None]]:
    """Split a page into prose and Markdown tables; a "Table …" caption line just above a table joins it."""
    blocks: list[tuple[str, list[str] | None]] = []
    prose: list[str] = []
    table: list[str] = []
    for line in page.split("\n") + [""]:
        if line.lstrip().startswith("|"):
            table.append(line.strip())
            continue
        if table:
            caption = [prose.pop()] if prose and prose[-1].lower().startswith("table") else []
            blocks.append(("\n".join(prose), None))
            blocks.append(("", caption + table))
            prose, table = [], []
        if line.strip():
            prose.append(line)
    blocks.append(("\n".join(prose), None))
    return [block for block in blocks if block[1] is not None or block[0].strip()]


def _table_chunks(lines: list[str], words: int) -> list[str]:
    """Split a table between rows so each piece stays near `words` words, repeating the caption and header row."""
    head_end = next((i for i, line in enumerate(lines) if line.startswith("|")), 0) + 1
    if head_end < len(lines) and set(lines[head_end]) <= set("|-: "):
        head_end += 1
    head, rows = lines[:head_end], lines[head_end:]
    head_words = sum(len(line.split()) for line in head)
    chunks: list[str] = []
    group: list[str] = []
    size = head_words
    for row in rows:
        row_words = len(row.split())
        if group and size + row_words > words:
            chunks.append("\n".join(head + group))
            group, size = [], head_words
        group.append(row)
        size += row_words
    chunks.append("\n".join(head + group))
    return chunks


def _to_passage(sentences: list[tuple[int, list[str]]]) -> Passage:
    return Passage(
        page_start=sentences[0][0],
        page_end=sentences[-1][0],
        text=" ".join(word for _, tokens in sentences for word in tokens),
    )
