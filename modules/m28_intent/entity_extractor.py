"""M28 Intent & Entity — entity_extractor.

Purpose
-------
Extracts entities (quantities, products, business lines) from text.

Boundary
--------
* Entity extraction (deterministic).

Code → tests/modules/m28_intent/test_entity_extractor.py · 🔒 locked (M28).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

_QUANTITY_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(kg|g|litre|ml|can|piece|dozen|pack|unit)")


class EntityExtractor:
    def __init__(self, products: Optional[List[str]] = None, business_lines: Optional[List[str]] = None) -> None:
        self.products = products or []
        self.business_lines = business_lines or [
            "veg", "fruits", "kirana", "ro_water", "alkaline_water", "laundry", "dehydration",
        ]

    def extract_quantities(self, text: str) -> List[tuple]:
        return [(value, unit) for value, unit in _QUANTITY_RE.findall(text.lower())]

    def extract(self, text: str) -> Dict[str, Any]:
        entities: Dict[str, Any] = {}
        lowered = text.lower()
        quantities = self.extract_quantities(text)
        if quantities:
            entities["quantities"] = quantities
        for product in self.products:
            if product.lower() in lowered:
                entities["product"] = product
                break
        for business_line in self.business_lines:
            if business_line in lowered:
                entities["business_line"] = business_line
                break
        return entities
