"""M28 Intent & Entity — intent_detector.

Purpose
-------
Detects intent from keyword patterns (deterministic NLU).

Boundary
--------
* Intent detection.

Code → tests/modules/m28_intent/test_intent_detector.py · 🔒 locked (M28).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from modules.m28_intent.language_normalizer import LanguageNormalizer

DEFAULT_PATTERNS: Dict[str, List[str]] = {
    "order": ["order", "buy", "want", "kavali", "కావాలి"],
    "reorder": ["reorder", "again", "same as last"],
    "status": ["status", "where is", "track"],
    "reminder": ["remind", "reminder"],
    "cancel": ["cancel"],
    "greeting": ["hi", "hello", "namaste", "నమస్తే"],
}


class IntentDetector:
    def __init__(self, patterns: Optional[Dict[str, List[str]]] = None) -> None:
        self.patterns = dict(patterns or DEFAULT_PATTERNS)
        self._normalizer = LanguageNormalizer()

    def add_pattern(self, intent: str, keyword: str) -> None:
        self.patterns.setdefault(intent, []).append(keyword)

    def detect(self, text: str) -> Optional[str]:
        result = self.detect_with_score(text)
        return result[0] if result else None

    def detect_with_score(self, text: str) -> Optional[Tuple[str, int]]:
        normalized = self._normalizer.normalize(text)
        best: Optional[Tuple[str, int]] = None
        for intent, keywords in self.patterns.items():
            score = sum(1 for kw in keywords if kw in normalized)
            if score > 0 and (best is None or score > best[1]):
                best = (intent, score)
        return best
