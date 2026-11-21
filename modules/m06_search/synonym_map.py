"""M06 Search & Discovery — synonym_map.

Purpose
-------
Maps synonyms and variant spellings (Telugu + English) to a canonical
term so a query like "tamata" or "తమాట" matches the catalogue term
"tomato".

Boundary
--------
* Pure in-memory mapping. No persistence, no search ranking.
* Consumed by search_service to expand query terms.

Code → tests/modules/m06_search/test_synonym_map.py · 🔒 locked (M06).
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Set


class SynonymMap:
    """Bidirectional synonym map keyed by canonical terms."""

    def __init__(self, case_sensitive: bool = False) -> None:
        self._case_sensitive = case_sensitive
        self._term_to_group: Dict[str, int] = {}
        self._groups: List[Set[str]] = []
        self._canonical: List[str] = []

    def _norm(self, term: str) -> str:
        term = term.strip()
        if not self._case_sensitive:
            term = term.lower()
        return term

    def add_group(
        self, terms: Iterable[str], canonical: Optional[str] = None
    ) -> int:
        """Register a synonym group; returns the group id."""
        unique: List[str] = []
        seen: Set[str] = set()
        for raw in terms:
            t = self._norm(raw)
            if t and t not in seen:
                seen.add(t)
                unique.append(t)
        if not unique:
            raise ValueError("SM-0001: synonym group cannot be empty")
        canonical = self._norm(canonical) if canonical else unique[0]

        existing = {self._term_to_group[t] for t in unique if t in self._term_to_group}
        if existing:
            target = min(existing)
            merged: Set[str] = set()
            for gid in existing:
                merged |= self._groups[gid]
            merged |= set(unique)
            merged.add(canonical)
            for gid in existing:
                self._groups[gid] = set()
            self._groups[target] = merged
            self._canonical[target] = canonical
            for t in merged:
                self._term_to_group[t] = target
            return target

        gid = len(self._groups)
        group = set(unique) | {canonical}
        self._groups.append(group)
        self._canonical.append(canonical)
        for t in group:
            self._term_to_group[t] = gid
        return gid

    def add_synonym(self, canonical: str, synonym: str) -> int:
        """Attach a single synonym to a (possibly new) canonical term."""
        gid = self.group_id(canonical)
        if gid is not None:
            syn = self._norm(synonym)
            self._groups[gid].add(syn)
            self._term_to_group[syn] = gid
            return gid
        return self.add_group([canonical, synonym], canonical=canonical)

    def group_id(self, term: str) -> Optional[int]:
        return self._term_to_group.get(self._norm(term))

    def canonicalize(self, term: str, default: Optional[str] = None) -> Optional[str]:
        gid = self.group_id(term)
        if gid is None:
            return default
        return self._canonical[gid]

    def expand(self, term: str) -> Set[str]:
        """All terms (including the term itself) equivalent to ``term``."""
        gid = self.group_id(term)
        if gid is None:
            return {self._norm(term)}
        return set(self._groups[gid])

    def group(self, term: str) -> Optional[Set[str]]:
        gid = self.group_id(term)
        if gid is None:
            return None
        return set(self._groups[gid])

    def all_terms(self) -> Set[str]:
        return set(self._term_to_group)

    def remove_term(self, term: str) -> bool:
        norm = self._norm(term)
        gid = self._term_to_group.get(norm)
        if gid is None:
            return False
        self._groups[gid].discard(norm)
        del self._term_to_group[norm]
        if not self._groups[gid]:
            self._canonical[gid] = ""
        return True

    def to_dict(self) -> Dict[str, List[str]]:
        return {
            self._canonical[gid]: sorted(group)
            for gid, group in enumerate(self._groups)
            if group
        }

    def __contains__(self, term: str) -> bool:
        return self._norm(term) in self._term_to_group

    def __len__(self) -> int:
        return sum(1 for g in self._groups if g)

    @classmethod
    def with_defaults(cls) -> "SynonymMap":
        m = cls()
        for canonical, synonyms in DEFAULT_SYNONYMS.items():
            m.add_group([canonical, *synonyms], canonical=canonical)
        return m


DEFAULT_SYNONYMS: Dict[str, List[str]] = {
    "tomato": ["tamata", "tamato", "తమాట", "టమోటా", "టమాటా"],
    "brinjal": ["eggplant", "aubergine", "vankaya", "వంకాయ"],
    "onion": ["ullipaya", "pyaz", "ఉల్లిపాయ", "ఎర్రగడ్డ"],
    "potato": ["aloo", "urlagadda", "bangaladumpa", "బంగాళాదుంప", "ఆలుగడ్డ"],
    "chilli": ["mirchi", "mirapakaya", "మిరపకాయ"],
    "coriander": ["kotthimeera", "dhaniya", "కొత్తిమీర"],
    "water": ["neeru", "నీళ్ళు", "నీరు"],
    "milk": ["paalu", "పాలు"],
    "rice": ["biyyam", "బియ్యం", "annam"],
    "sugar": ["chekkera", "చక్కెర", "పంచదార"],
}
