"""M06 Search & Discovery — spell_corrector.

Purpose
-------
Corrects typos and fuzzy-matches query tokens against the catalogue
vocabulary ("tomaato" -> "tomato").

Boundary
--------
* Pure in-memory, frequency-weighted. No persistence.
* Consumed by search_service for candidate expansion.

Code → tests/modules/m06_search/test_spell_corrector.py · 🔒 locked (M06).
"""

from __future__ import annotations

import re
from collections import Counter
from typing import Iterable, List, Optional, Set

_DEFAULT_ALPHABET = set("abcdefghijklmnopqrstuvwxyz0123456789")


def levenshtein(a: str, b: str) -> int:
    """Edit distance between two strings."""
    a = a.lower()
    b = b.lower()
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(cur[-1] + 1, prev[j] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


class SpellCorrector:
    """Frequency-weighted edit-distance spell corrector (Norvig-style)."""

    def __init__(
        self,
        corpus: Optional[Iterable[str]] = None,
        max_edit_distance: int = 2,
    ) -> None:
        if max_edit_distance < 1:
            raise ValueError("SC-0001: max_edit_distance must be >= 1")
        self._frequencies: Counter = Counter()
        self._alphabet: Set[str] = set(_DEFAULT_ALPHABET)
        self._max_edit_distance = max_edit_distance
        if corpus:
            self.train(corpus)

    @staticmethod
    def _normalize(word: str) -> str:
        return re.sub(r"[^a-z0-9]", "", word.strip().lower())

    def train(self, words: Iterable[str]) -> None:
        for w in words:
            self.add_word(w)

    def add_word(self, word: str, weight: int = 1) -> None:
        w = self._normalize(word)
        if not w:
            return
        self._frequencies[w] += weight
        self._alphabet.update(w)

    def vocabulary(self) -> List[str]:
        return list(self._frequencies)

    def is_known(self, word: str) -> bool:
        return self._normalize(word) in self._frequencies

    def known(self, words: Iterable[str]) -> Set[str]:
        return {self._normalize(w) for w in words if self.is_known(w)}

    def edits1(self, word: str) -> Set[str]:
        w = self._normalize(word)
        splits = [(w[:i], w[i:]) for i in range(len(w) + 1)]
        deletes = {l + r[1:] for l, r in splits if r}
        transposes = {l + r[1] + r[0] + r[2:] for l, r in splits if len(r) > 1}
        replaces = {l + c + r[1:] for l, r in splits if r for c in self._alphabet}
        inserts = {l + c + r for l, r in splits for c in self._alphabet}
        return deletes | transposes | replaces | inserts

    def edits(self, word: str, distance: int) -> Set[str]:
        current = {self._normalize(word)}
        for _ in range(distance):
            current = {e for w in current for e in self.edits1(w)}
        return current

    def candidates(
        self, word: str, max_distance: Optional[int] = None
    ) -> List[str]:
        w = self._normalize(word)
        if not w:
            return []
        md = self._max_edit_distance if max_distance is None else max_distance
        found: Set[str] = set()
        for d in range(1, md + 1):
            found |= self.known(self.edits(w, d))
            if found:
                break  # prefer the smallest edit distance
        return sorted(found, key=lambda c: -self._frequencies[c])

    def correct(
        self, word: str, max_distance: Optional[int] = None
    ) -> Optional[str]:
        w = self._normalize(word)
        if not w:
            return None
        if self.is_known(w):
            return w
        cands = self.candidates(w, max_distance)
        return cands[0] if cands else None

    def suggest(
        self,
        word: str,
        limit: int = 5,
        max_distance: Optional[int] = None,
    ) -> List[str]:
        if limit < 0:
            raise ValueError("SC-0002: limit must be >= 0")
        return self.candidates(word, max_distance)[:limit]

    def __len__(self) -> int:
        return len(self._frequencies)
