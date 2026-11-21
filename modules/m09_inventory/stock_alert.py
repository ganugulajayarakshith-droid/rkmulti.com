"""M09 Inventory — stock_alert.

Purpose
-------
Low/critical stock thresholds and alert evaluation.

Boundary
--------
* Alert logic only (delivery via M48). Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_stock_alert.py · 🔒 locked (M09).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Optional, Tuple


class StockAlert:
    def __init__(self) -> None:
        self._thresholds: Dict[str, Tuple[Optional[Decimal], Optional[Decimal]]] = {}

    def set_threshold(self, product_id: str, *, low: object = None, critical: object = None) -> None:
        low_v = Decimal(str(low)) if low is not None else None
        crit_v = Decimal(str(critical)) if critical is not None else None
        if low_v is not None and crit_v is not None and crit_v > low_v:
            raise ValueError("ALERT-0001: critical must be <= low")
        self._thresholds[product_id] = (low_v, crit_v)

    def check(self, product_id: str, level: object) -> str:
        value = Decimal(str(level))
        thresholds = self._thresholds.get(product_id)
        if thresholds is None:
            return "ok"
        low, critical = thresholds
        if critical is not None and value <= critical:
            return "critical"
        if low is not None and value <= low:
            return "low"
        return "ok"

    def check_all(self, levels: Dict[str, object]) -> List[Tuple[str, str]]:
        results = []
        for product_id, level in levels.items():
            status = self.check(product_id, level)
            if status != "ok":
                results.append((product_id, status))
        return results

    def clear_threshold(self, product_id: str) -> bool:
        return self._thresholds.pop(product_id, None) is not None
