"""M60 Inter-Branch Inventory — transfer_requisition.

Purpose
-------
A branch's request to source stock from another branch, with line items and
approval/fulfilment status.

Boundary
--------
* Request data + status transitions. Movement/stock logic lives elsewhere.

Code → tests/modules/m60_inter_branch/test_transfer_requisition.py · 🔒 locked (M60).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Optional

_VALID_STATUS = {"draft", "submitted", "approved", "rejected", "fulfilled", "cancelled"}


@dataclass
class RequisitionLine:
    product_id: str
    quantity: Decimal


class TransferRequisition:
    def __init__(
        self,
        requisition_id: str,
        from_branch: str,
        to_branch: str,
        *,
        status: str = "draft",
        lines: Optional[List[RequisitionLine]] = None,
    ) -> None:
        if not requisition_id.strip():
            raise ValueError("TRQ-0001: requisition_id cannot be empty")
        if not from_branch.strip():
            raise ValueError("TRQ-0002: from_branch cannot be empty")
        if not to_branch.strip():
            raise ValueError("TRQ-0003: to_branch cannot be empty")
        if from_branch.strip() == to_branch.strip():
            raise ValueError("TRQ-0004: branches must differ")
        if status not in _VALID_STATUS:
            raise ValueError(f"TRQ-0005: invalid status {status!r}")
        self.requisition_id = requisition_id.strip()
        self.from_branch = from_branch.strip()
        self.to_branch = to_branch.strip()
        self.status = status
        self._lines: List[RequisitionLine] = []
        for line in lines or []:
            self.add_line(line.product_id, line.quantity)

    def add_line(self, product_id: str, quantity: object) -> RequisitionLine:
        if not product_id.strip():
            raise ValueError("TRQ-0006: product_id cannot be empty")
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("TRQ-0007: quantity must be > 0")
        line = RequisitionLine(product_id.strip(), value)
        self._lines.append(line)
        return line

    def lines(self) -> List[RequisitionLine]:
        return list(self._lines)

    def total_quantity(self) -> Decimal:
        return sum((line.quantity for line in self._lines), Decimal("0"))

    def _transition(self, target: str, allowed: set) -> None:
        if self.status not in allowed:
            raise ValueError(f"TRQ-0008: cannot move from {self.status!r} to {target!r}")
        self.status = target

    def submit(self) -> None:
        self._transition("submitted", {"draft"})

    def approve(self) -> None:
        self._transition("approved", {"submitted"})

    def reject(self) -> None:
        self._transition("rejected", {"submitted"})

    def fulfil(self) -> None:
        self._transition("fulfilled", {"approved"})

    def cancel(self) -> None:
        self._transition("cancelled", {"draft", "submitted"})

    def to_dict(self) -> Dict[str, Any]:
        return {
            "requisition_id": self.requisition_id,
            "from_branch": self.from_branch,
            "to_branch": self.to_branch,
            "status": self.status,
            "total_quantity": str(self.total_quantity()),
            "line_count": len(self._lines),
        }
