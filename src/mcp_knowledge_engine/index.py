import heapq
import math
import re
from collections import defaultdict
from collections.abc import Collection, Iterator
from dataclasses import dataclass

_TOKEN_RE = re.compile(r"\w+")
_STOPWORDS = frozenset(
    "a an and are as at be but by for from has have in is it its of on or that the this to was were will with".split()
)
_K1 = 1.2
_B = 0.75
_KEYWORD_WEIGHT = 1.5


def iter_tokens(text: str) -> Iterator[tuple[str, int, int]]:
    for match in _TOKEN_RE.finditer(text):
        token = match.group().casefold()
        if (len(token) > 1 or token.isdigit()) and token not in _STOPWORDS:
            yield token, match.start(), match.end()


def tokenize(text: str) -> list[str]:
    return [token for token, _, _ in iter_tokens(text)]


@dataclass(frozen=True)
class Hit:
    doc_id: str
    page: int
    score: float
    terms: tuple[str, ...]


class PageIndex:
    """Inverted index over pages, ranked with BM25 plus a boost when query terms appear close together."""

    def __init__(self) -> None:
        self._postings: dict[str, dict[int, list[int]]] = {}
        self._pages: dict[int, tuple[str, int, int]] = {}
        self._page_terms: dict[int, frozenset[str]] = {}
        self._doc_pages: dict[str, list[int]] = {}
        self._next_id = 0
        self._total_tokens = 0

    @property
    def page_count(self) -> int:
        return len(self._pages)

    def add_document(self, doc_id: str, pages: list[str]) -> None:
        self.remove_document(doc_id)
        page_ids = []
        for page_number, text in enumerate(pages, start=1):
            tokens = tokenize(text)
            if not tokens:
                continue
            page_id = self._next_id
            self._next_id += 1
            for position, token in enumerate(tokens):
                self._postings.setdefault(token, {}).setdefault(page_id, []).append(position)
            self._pages[page_id] = (doc_id, page_number, len(tokens))
            self._page_terms[page_id] = frozenset(tokens)
            self._total_tokens += len(tokens)
            page_ids.append(page_id)
        self._doc_pages[doc_id] = page_ids

    def remove_document(self, doc_id: str) -> None:
        for page_id in self._doc_pages.pop(doc_id, []):
            self._total_tokens -= self._pages.pop(page_id)[2]
            for term in self._page_terms.pop(page_id):
                postings = self._postings[term]
                del postings[page_id]
                if not postings:
                    del self._postings[term]

    def search(self, query: str, limit: int, boosted_terms: Collection[str] = ()) -> list[Hit]:
        terms = list(dict.fromkeys(tokenize(query)))
        page_total = len(self._pages)
        if not terms or not page_total:
            return []
        average_length = self._total_tokens / page_total

        scores: dict[int, float] = defaultdict(float)
        matched: dict[int, list[str]] = defaultdict(list)
        for term in terms:
            postings = self._postings.get(term)
            if not postings:
                continue
            idf = math.log(1 + (page_total - len(postings) + 0.5) / (len(postings) + 0.5))
            weight = idf * (_KEYWORD_WEIGHT if term in boosted_terms else 1.0)
            for page_id, positions in postings.items():
                tf = len(positions)
                length = self._pages[page_id][2]
                scores[page_id] += weight * tf * (_K1 + 1) / (tf + _K1 * (1 - _B + _B * length / average_length))
                matched[page_id].append(term)

        for page_id, found in matched.items():
            if len(found) > 1:
                span = _smallest_span([self._postings[term][page_id] for term in found])
                slack = span - (len(found) - 1)
                scores[page_id] *= 1 + 1 / (1 + slack / 5)

        best = heapq.nlargest(limit, scores.items(), key=lambda item: item[1])
        return [
            Hit(doc_id=self._pages[page_id][0], page=self._pages[page_id][1], score=score, terms=tuple(matched[page_id]))
            for page_id, score in best
        ]


def _smallest_span(position_lists: list[list[int]]) -> int:
    """Smallest distance between positions that covers one occurrence from every list."""
    heap = [(positions[0], i, 0) for i, positions in enumerate(position_lists)]
    heapq.heapify(heap)
    highest = max(positions[0] for positions in position_lists)
    best = highest - heap[0][0]
    while True:
        lowest, list_index, offset = heapq.heappop(heap)
        best = min(best, highest - lowest)
        positions = position_lists[list_index]
        if offset + 1 == len(positions):
            return best
        following = positions[offset + 1]
        highest = max(highest, following)
        heapq.heappush(heap, (following, list_index, offset + 1))


def make_excerpt(text: str, terms: Collection[str], width: int) -> str:
    """A window of roughly `width` characters around the densest cluster of terms, with matches in bold."""
    if not text:
        return ""
    occurrences = [(start, end, token) for token, start, end in iter_tokens(text) if token in terms]
    if not occurrences:
        return _clip(text, 0, width)

    best_start, best_count = occurrences[0][0], 0
    for i, (start, _, _) in enumerate(occurrences[:200]):
        distinct = {token for s, _, token in occurrences[i:] if s < start + width}
        if len(distinct) > best_count:
            best_start, best_count = start, len(distinct)

    window_start = max(0, best_start - width // 5)
    window_end = min(len(text), window_start + width)
    if window_start > 0:
        space = text.find(" ", window_start, best_start)
        window_start = space + 1 if space != -1 else window_start
    if window_end < len(text):
        space = text.rfind(" ", window_start, window_end)
        window_end = space if space > window_start else window_end

    parts = []
    cursor = window_start
    for start, end, _ in occurrences:
        if start < window_start or end > window_end:
            continue
        parts.append(text[cursor:start])
        parts.append(f"**{text[start:end]}**")
        cursor = end
    parts.append(text[cursor:window_end])
    excerpt = "".join(parts).replace("\n", " ")
    return ("…" if window_start > 0 else "") + excerpt + ("…" if window_end < len(text) else "")


def _clip(text: str, start: int, width: int) -> str:
    excerpt = text[start : start + width].replace("\n", " ")
    return excerpt + ("…" if start + width < len(text) else "")
