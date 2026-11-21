"""M36 Recommendation — substitution_suggester.

Purpose
-------
Suggests substitutes for a product from a curated alternatives map, optionally
filtered to what is actually in stock.

Boundary
--------
* Substitution lookup only.

Code → tests/modules/m36_recommendation/test_substitution_suggester.py · 🔒 locked (M36).
"""

from __future__ import annotations

from typing import Dict, List, Optional


class SubstitutionSuggester:
    """Curated product → alternatives mapping."""

    def __init__(self, substitutes: Optional[Dict[str, List[str]]] = None) -> None:
        self._substitutes: Dict[str, List[str]] = {}
        for product, alternatives in (substitutes or {}).items():
            self.set_substitutes(product, alternatives)

    def set_substitutes(self, product: str, alternatives: List[str]) -> None:
        if not product.strip():
            raise ValueError("SB-0001: product cannot be empty")
        if not isinstance(alternatives, list):
            raise TypeError("SB-0002: alternatives must be a list")
        self._substitutes[product.strip()] = [a.strip() for a in alternatives if a.strip()]

    def suggest(self, product: str, *, available: Optional[List[str]] = None) -> List[str]:
        alternatives = self._substitutes.get(product, [])
        if available is not None:
            alternatives = [a for a in alternatives if a in available]
        return list(alternatives)

    def to_dict(self) -> Dict[str, List[str]]:
        return {k: list(v) for k, v in self._substitutes.items()}

    def __len__(self) -> int:
        return len(self._substitutes)
