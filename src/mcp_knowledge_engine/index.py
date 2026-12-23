import heapq
import math
import re
from collections import defaultdict
from collections.abc import Collection, Iterator
from dataclasses import dataclass
from functools import lru_cache

import snowballstemmer

_TOKEN_RE = re.compile(r"[^\W\d_]+|\d+")
_PHRASE_RE = re.compile(r'"([^"]+)"')
_STOPWORDS = frozenset(
    "a an and are as at be but by can do does for from has have how i in is it its of on or that the this to was "
    "were what when where which who why will with".split()
)
_K1 = 1.2
_B = 0.75
_KEYWORD_WEIGHT = 1.5
_PHRASE_BOOST = 2.0
_stemmer = snowballstemmer.stemmer("english")


@lru_cache(maxsize=200_000)
def _stem(word: str) -> str:
    return word if word.isdigit() else _stemmer.stemWord(word)


def iter_tokens(text: str) -> Iterator[tuple[str, int, int]]:
    """Yield (stemmed term, start, end) for every indexable word."""
    for match in _TOKEN_RE.finditer(text):
        word = match.group().casefold()
        if (len(word) > 1 or word.isdigit()) and word not in _STOPWORDS:
            yield _stem(word), match.start(), match.end()


def tokenize(text: str) -> list[str]:
    return [term for term, _, _ in iter_tokens(text)]


def query_terms(query: str) -> list[str]:
    return list(dict.fromkeys(tokenize(query)))


@dataclass(frozen=True)
class Hit:
    doc_id: str
    unit: int
    score: float
    terms: tuple[str, ...]


class KeywordIndex:
    """Inverted index over text units (passages), ranked with BM25, a proximity boost and quoted-phrase boosts."""

    def __init__(self) -> None:
        self._postings: dict[str, dict[int, list[int]]] = {}
        self._units: dict[int, tuple[str, int, int]] = {}
        self._unit_terms: dict[int, frozenset[str]] = {}
        self._doc_units: dict[str, list[int]] = {}
        self._next_id = 0
        self._total_tokens = 0

    @property
    def unit_count(self) -> int:
        return len(self._units)

    def add_document(self, doc_id: str, texts: list[str]) -> None:
        self.remove_document(doc_id)
        ids = []
        for number, text in enumerate(texts):
            tokens = tokenize(text)
            if not tokens:
                continue
            unit_id = self._next_id
            self._next_id += 1
            for position, token in enumerate(tokens):
                self._postings.setdefault(token, {}).setdefault(unit_id, []).append(position)
            self._units[unit_id] = (doc_id, number, len(tokens))
            self._unit_terms[unit_id] = frozenset(tokens)
            self._total_tokens += len(tokens)
            ids.append(unit_id)
        self._doc_units[doc_id] = ids

    def remove_document(self, doc_id: str) -> None:
        for unit_id in self._doc_units.pop(doc_id, []):
            self._total_tokens -= self._units.pop(unit_id)[2]
            for term in self._unit_terms.pop(unit_id):
                postings = self._postings[term]
                del postings[unit_id]
                if not postings:
                    del self._postings[term]

    def search(self, query: str, limit: int, boosted_terms: Collection[str] = ()) -> list[Hit]:
        terms = query_terms(query)
        unit_total = len(self._units)
        if not terms or not unit_total:
            return []
        average_length = self._total_tokens / unit_total

        scores: dict[int, float] = defaultdict(float)
        matched: dict[int, list[str]] = defaultdict(list)
        for term in terms:
            postings = self._postings.get(term)
            if not postings:
                continue
            idf = math.log(1 + (unit_total - len(postings) + 0.5) / (len(postings) + 0.5))
            weight = idf * (_KEYWORD_WEIGHT if term in boosted_terms else 1.0)
            for unit_id, positions in postings.items():
                tf = len(positions)
                length = self._units[unit_id][2]
                scores[unit_id] += weight * tf * (_K1 + 1) / (tf + _K1 * (1 - _B + _B * length / average_length))
                matched[unit_id].append(term)

        phrases = [tokenize(phrase) for phrase in _PHRASE_RE.findall(query)]
        phrases = [phrase for phrase in phrases if len(phrase) > 1]
        for unit_id, found in matched.items():
            if len(found) > 1:
                span = _smallest_span([self._postings[term][unit_id] for term in found])
                slack = span - (len(found) - 1)
                scores[unit_id] *= 1 + 1 / (1 + slack / 5)
            for phrase in phrases:
                if self._contains_phrase(unit_id, phrase):
                    scores[unit_id] *= _PHRASE_BOOST

        best = heapq.nlargest(limit, scores.items(), key=lambda item: item[1])
        return [
            Hit(doc_id=self._units[unit_id][0], unit=self._units[unit_id][1], score=score, terms=tuple(matched[unit_id]))
            for unit_id, score in best
        ]

    def _contains_phrase(self, unit_id: int, phrase: list[str]) -> bool:
        lists = []
        for term in phrase:
            positions = self._postings.get(term, {}).get(unit_id)
            if positions is None:
                return False
            lists.append(set(positions))
        return any(all(start + offset in lists[offset] for offset in range(1, len(phrase))) for start in lists[0])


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
    if len(text) <= width:
        window_start, window_end = 0, len(text)
    elif not occurrences:
        window_start, window_end = 0, width
    else:
        best_start, best_count = occurrences[0][0], 0
        for i, (start, _, _) in enumerate(occurrences[:200]):
            distinct = {token for s, _, token in occurrences[i:] if s < start + width}
            if len(distinct) > best_count:
                best_start, best_count = start, len(distinct)
        window_start = max(0, best_start - width // 5)
        window_end = min(len(text), window_start + width)
    if window_start > 0:
        space = text.find(" ", window_start)
        window_start = space + 1 if 0 <= space < window_end else window_start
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
