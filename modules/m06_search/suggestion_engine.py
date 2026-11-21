"""M06 Search & Discovery — suggestion_engine.

Purpose
-------
Provides query autocomplete ("su" -> "sugar") and "did-you-mean"
suggestions using a prefix trie plus a spell corrector.

Boundary
--------
* Pure in-memory. No persistence, no product ranking.
* Consumed by the search UI for typeahead.

Code → tests/modules/m06_search/test_suggestion_engine.py · 🔒 locked (M06).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

from modules.m06_search.spell_corrector import SpellCorrector


@dataclass
class Suggestion:
    term: str
    weight: float


class _TrieNode:
    __slots__ = ("children", "weight", "is_terminal")

    def __init__(self) -> None:
        self.children: Dict[str, "_TrieNode"] = {}
        self.weight: float = 0.0
        self.is_terminal: bool = False


class SuggestionEngine:
    """Prefix-trie autocomplete with frequency weighting."""

    def __init__(self, spell_corrector: Optional[SpellCorrector] = None) -> None:
        self._root = _TrieNode()
        self._spell = spell_corrector or SpellCorrector()
        self._weights: Dict[str, float] = {}

    @staticmethod
    def _normalize(term: str) -> str:
        return term.strip().lower()

    def add_term(self, term: str, weight: float = 1.0) -> None:
        t = self._normalize(term)
        if not t:
            return
        if weight < 0:
            raise ValueError("SE-0001: weight must be >= 0")
        self._weights[t] = self._weights.get(t, 0.0) + weight
        self._spell.add_word(t)
        node = self._root
        for ch in t:
            node = node.children.setdefault(ch, _TrieNode())
        node.is_terminal = True
        node.weight = self._weights[t]

    def add_terms(self, terms: Iterable[str], weight: float = 1.0) -> None:
        for t in terms:
            self.add_term(t, weight)

    def remove_term(self, term: str) -> bool:
        t = self._normalize(term)
        if t not in self._weights:
            return False
        del self._weights[t]
        self._rebuild_trie()
        return True

    def _rebuild_trie(self) -> None:
        self._root = _TrieNode()
        for t, w in self._weights.items():
            node = self._root
            for ch in t:
                node = node.children.setdefault(ch, _TrieNode())
            node.is_terminal = True
            node.weight = w

    def _collect(self, node: _TrieNode, prefix: str, out: List[Suggestion]) -> None:
        if node.is_terminal:
            out.append(Suggestion(prefix, node.weight))
        for ch in sorted(node.children):
            self._collect(node.children[ch], prefix + ch, out)

    def suggest(self, prefix: str, limit: int = 10) -> List[Suggestion]:
        if limit < 0:
            raise ValueError("SE-0002: limit must be >= 0")
        p = self._normalize(prefix)
        node = self._root
        for ch in p:
            node = node.children.get(ch)
            if node is None:
                return []
        out: List[Suggestion] = []
        self._collect(node, p, out)
        out.sort(key=lambda s: (-s.weight, s.term))
        return out[:limit]

    def did_you_mean(self, query: str, limit: int = 3) -> List[str]:
        words = query.split()
        corrected = [self._spell.correct(w) or w for w in words]
        joined = " ".join(corrected)
        return [joined][:limit] if joined != query else []

    def top_terms(self, limit: int = 10) -> List[Suggestion]:
        if limit < 0:
            raise ValueError("SE-0003: limit must be >= 0")
        out: List[Suggestion] = []
        self._collect(self._root, "", out)
        out.sort(key=lambda s: (-s.weight, s.term))
        return out[:limit]

    def __len__(self) -> int:
        return len(self._weights)

    def __contains__(self, term: str) -> bool:
        return self._normalize(term) in self._weights
