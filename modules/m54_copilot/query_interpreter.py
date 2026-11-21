"""M54 Copilot — query_interpreter.

Purpose
-------
Interprets a natural-language query into an intent and optional business line.

Boundary
--------
* Keyword-based interpretation only. No execution (AI never executes directly).

Code → tests/modules/m54_copilot/test_query_interpreter.py · 🔒 locked (M54).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

_INTENT_KEYWORDS = {
    "sales": ("sales", "revenue", "turnover"),
    "stock": ("stock", "inventory"),
    "profit": ("profit", "margin"),
    "orders": ("order", "orders"),
    "customers": ("customer", "customers"),
}
_BUSINESS_LINES = ["veg", "fruits", "kirana", "ro_water", "alkaline_water", "laundry", "dehydration"]


class QueryInterpreter:
    """Interprets a query into intent + business line."""

    def interpret(self, query: str) -> Dict[str, Any]:
        if not query.strip():
            raise ValueError("QIN-0001: query cannot be empty")
        lowered = query.lower()
        intent = "unknown"
        for name, keywords in _INTENT_KEYWORDS.items():
            if any(keyword in lowered for keyword in keywords):
                intent = name
                break
        business_line: Optional[str] = next((bl for bl in _BUSINESS_LINES if bl in lowered), None)
        return {"intent": intent, "business_line": business_line, "raw": query.strip()}

    def to_dict(self) -> Dict[str, Any]:
        return {"intents": sorted(_INTENT_KEYWORDS), "business_lines": _BUSINESS_LINES}
