"""M28 Intent & Entity — context_analyzer.

Purpose
-------
Analyses a parsed request for missing required entities and confidence.

Boundary
--------
* NLU analysis.

Code → tests/modules/m28_intent/test_context_analyzer.py · 🔒 locked (M28).
"""

from __future__ import annotations

from typing import List

from modules.m28_intent.request_parser import ParsedRequest


class ContextAnalyzer:
    def missing_entities(self, request: ParsedRequest, required: List[str]) -> List[str]:
        return [key for key in required if key not in request.entities]

    def has_entity(self, request: ParsedRequest, key: str) -> bool:
        return key in request.entities

    def confidence(self, request: ParsedRequest, required: List[str]) -> float:
        if not required:
            return 1.0
        present = len(required) - len(self.missing_entities(request, required))
        return present / len(required)
