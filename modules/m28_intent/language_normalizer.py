"""M28 Intent & Entity — language_normalizer.

Purpose
-------
Normalises natural-language input (lowercase, strip, collapse spaces).

Boundary
--------
* Text normalisation.

Code → tests/modules/m28_intent/test_language_normalizer.py · 🔒 locked (M28).
"""

from __future__ import annotations


class LanguageNormalizer:
    def normalize(self, text: str) -> str:
        return " ".join(text.strip().lower().split())
