"""M05 Product Catalog — product_price_rule.

Purpose
-------
Price rule reference (condition + adjustment) attached to products.
Rule evaluation lives in M07/M35.

Boundary
--------
* Data/reference only. Money uses Decimal.

Code → tests/modules/m05_catalog/test_product_price_rule.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_TYPES = {"percent_discount", "flat_discount", "markup", "floor"}


class ProductPriceRule:
    def __init__(
        self,
        rule_id: str,
        name: str,
        rule_type: str,
        adjustment: object,
        *,
        condition: Optional[Dict[str, Any]] = None,
        product_id: Optional[str] = None,
        is_active: bool = True,
    ) -> None:
        if not rule_id.strip():
            raise ValueError("RULE-0001: rule_id cannot be empty")
        if not name.strip():
            raise ValueError("RULE-0002: name cannot be empty")
        if rule_type not in _VALID_TYPES:
            raise ValueError(f"RULE-0003: invalid rule_type {rule_type!r}")
        self.rule_id = rule_id.strip()
        self.name = name.strip()
        self.rule_type = rule_type
        self.adjustment = Decimal(str(adjustment))
        self.condition = dict(condition or {})
        self.product_id = product_id
        self.is_active = is_active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "name": self.name,
            "rule_type": self.rule_type,
            "adjustment": str(self.adjustment),
            "condition": dict(self.condition),
            "product_id": self.product_id,
            "is_active": self.is_active,
        }
