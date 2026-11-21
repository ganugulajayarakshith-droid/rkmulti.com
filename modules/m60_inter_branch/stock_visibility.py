"""M60 Inter-Branch Inventory — stock_visibility.

Purpose
-------
Cross-branch stock visibility: aggregate and per-branch on-hand quantities,
reusing M09 StockTracker per branch.

Boundary
--------
* Read model + movement recording. Quantity uses Decimal.

Code → tests/modules/m60_inter_branch/test_stock_visibility.py · 🔒 locked (M60).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Optional

from modules.m09_inventory.stock_tracker import StockTracker


class StockVisibility:
    def __init__(self) -> None:
        self._trackers: Dict[str, StockTracker] = {}

    def register(self, branch_code: str, tracker: Optional[StockTracker] = None) -> StockTracker:
        if not branch_code.strip():
            raise ValueError("SV-0001: branch_code cannot be empty")
        value = tracker if tracker is not None else StockTracker()
        self._trackers[branch_code.strip()] = value
        return value

    def branch_stock(self, branch_code: str, product_id: str) -> Decimal:
        tracker = self._trackers.get(branch_code.strip())
        if tracker is None:
            return Decimal("0")
        return tracker.net_quantity(product_id)

    def total_stock(self, product_id: str) -> Decimal:
        return sum(
            (tracker.net_quantity(product_id) for tracker in self._trackers.values()),
            Decimal("0"),
        )

    def branches_with_stock(self, product_id: str) -> Dict[str, Decimal]:
        result: Dict[str, Decimal] = {}
        for branch_code, tracker in self._trackers.items():
            quantity = tracker.net_quantity(product_id)
            if quantity > 0:
                result[branch_code] = quantity
        return result

    def branches(self) -> List[str]:
        return sorted(self._trackers)

    def _get_or_create(self, branch_code: str) -> StockTracker:
        if not branch_code.strip():
            raise ValueError("SV-0001: branch_code cannot be empty")
        if branch_code.strip() not in self._trackers:
            self._trackers[branch_code.strip()] = StockTracker()
        return self._trackers[branch_code.strip()]

    def record_in(self, branch_code: str, product_id: str, quantity: object, *, reference: Optional[str] = None) -> None:
        tracker = self._get_or_create(branch_code)
        tracker.record("in", product_id, quantity, reference)

    def record_out(self, branch_code: str, product_id: str, quantity: object, *, reference: Optional[str] = None) -> None:
        tracker = self._get_or_create(branch_code)
        tracker.record("out", product_id, quantity, reference)

    def __len__(self) -> int:
        return len(self._trackers)
