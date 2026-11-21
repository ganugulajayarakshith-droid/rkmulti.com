"""M60 Inter-Branch Inventory — transfer_fulfillment.

Purpose
-------
Plans and executes inter-branch fulfilment against per-branch stock trackers
(M09 StockTracker).

Boundary
--------
* Fulfilment planning + stock movement. Quantity uses Decimal.

Code → tests/modules/m60_inter_branch/test_transfer_fulfillment.py · 🔒 locked (M60).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Dict, Optional

from modules.m09_inventory.stock_tracker import StockTracker
from modules.m60_inter_branch.transfer_requisition import TransferRequisition


@dataclass
class FulfillmentPlan:
    requisition_id: str
    product_id: str
    quantity: Decimal
    source_branch: str
    to_branch: str
    available: Decimal


class TransferFulfillment:
    def __init__(self) -> None:
        self._trackers: Dict[str, StockTracker] = {}

    def register_branch(self, branch_code: str, tracker: Optional[StockTracker] = None) -> StockTracker:
        if not branch_code.strip():
            raise ValueError("TFF-0001: branch_code cannot be empty")
        value = tracker if tracker is not None else StockTracker()
        self._trackers[branch_code.strip()] = value
        return value

    def available(self, branch_code: str, product_id: str) -> Decimal:
        tracker = self._trackers.get(branch_code.strip())
        if tracker is None:
            return Decimal("0")
        return tracker.net_quantity(product_id)

    def total_available(self, product_id: str) -> Decimal:
        return sum((tracker.net_quantity(product_id) for tracker in self._trackers.values()), Decimal("0"))

    def find_source(self, product_id: str, quantity: object, *, exclude_branch: Optional[str] = None) -> Optional[str]:
        needed = Decimal(str(quantity))
        for branch_code, tracker in self._trackers.items():
            if branch_code == exclude_branch:
                continue
            if tracker.net_quantity(product_id) >= needed:
                return branch_code
        return None

    def plan(self, requisition: TransferRequisition, product_id: str, quantity: object) -> FulfillmentPlan:
        needed = Decimal(str(quantity))
        if needed <= 0:
            raise ValueError("TFF-0002: quantity must be > 0")
        source = requisition.from_branch
        available = self.available(source, product_id)
        if available < needed:
            raise ValueError(f"TFF-0003: insufficient stock at {source!r}")
        return FulfillmentPlan(
            requisition_id=requisition.requisition_id,
            product_id=product_id.strip(),
            quantity=needed,
            source_branch=source,
            to_branch=requisition.to_branch,
            available=available,
        )

    def execute(self, plan: FulfillmentPlan) -> None:
        source = self._trackers[plan.source_branch]
        if plan.to_branch not in self._trackers:
            self._trackers[plan.to_branch] = StockTracker()
        destination = self._trackers[plan.to_branch]
        source.record("out", plan.product_id, plan.quantity, reference=plan.requisition_id)
        destination.record("in", plan.product_id, plan.quantity, reference=plan.requisition_id)
