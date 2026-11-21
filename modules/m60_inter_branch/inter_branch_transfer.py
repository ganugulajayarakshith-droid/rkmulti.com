"""M60 Inter-Branch Inventory — inter_branch_transfer.

Purpose
-------
The actual inter-branch stock movement, recorded through the M09
StockTransfer ledger, with dispatch/receive status.

Boundary
--------
* Movement ledger + status. Quantity uses Decimal.

Code → tests/modules/m60_inter_branch/test_inter_branch_transfer.py · 🔒 locked (M60).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m09_inventory.stock_transfer import StockTransfer

_VALID_STATUS = {"dispatched", "in_transit", "received", "cancelled"}


@dataclass
class TransferLine:
    product_id: str
    quantity: Decimal


class InterBranchTransfer:
    def __init__(
        self,
        transfer_id: str,
        from_branch: str,
        to_branch: str,
        *,
        status: str = "dispatched",
        lines: Optional[List[TransferLine]] = None,
    ) -> None:
        if not transfer_id.strip():
            raise ValueError("IBT-0001: transfer_id cannot be empty")
        if not from_branch.strip():
            raise ValueError("IBT-0002: from_branch cannot be empty")
        if not to_branch.strip():
            raise ValueError("IBT-0003: to_branch cannot be empty")
        if from_branch.strip() == to_branch.strip():
            raise ValueError("IBT-0004: branches must differ")
        if status not in _VALID_STATUS:
            raise ValueError(f"IBT-0005: invalid status {status!r}")
        self.transfer_id = transfer_id.strip()
        self.from_branch = from_branch.strip()
        self.to_branch = to_branch.strip()
        self.status = status
        self._ledger = StockTransfer()
        self._lines: List[TransferLine] = []
        for line in lines or []:
            self.add_line(line.product_id, line.quantity)

    def add_line(self, product_id: str, quantity: object) -> TransferLine:
        if not product_id.strip():
            raise ValueError("IBT-0006: product_id cannot be empty")
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("IBT-0007: quantity must be > 0")
        self._ledger.transfer(product_id.strip(), value, self.from_branch, self.to_branch)
        line = TransferLine(product_id.strip(), value)
        self._lines.append(line)
        return line

    def lines(self) -> List[TransferLine]:
        return list(self._lines)

    def total_quantity(self) -> Decimal:
        return sum((line.quantity for line in self._lines), Decimal("0"))

    def mark_in_transit(self) -> None:
        if self.status != "dispatched":
            raise ValueError("IBT-0008: only dispatched transfers can be marked in transit")
        self.status = "in_transit"

    def receive(self) -> None:
        if self.status not in {"dispatched", "in_transit"}:
            raise ValueError("IBT-0009: transfer cannot be received from current status")
        self.status = "received"

    def cancel(self) -> None:
        if self.status == "received":
            raise ValueError("IBT-0010: received transfers cannot be cancelled")
        self.status = "cancelled"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "transfer_id": self.transfer_id,
            "from_branch": self.from_branch,
            "to_branch": self.to_branch,
            "status": self.status,
            "total_quantity": str(self.total_quantity()),
            "line_count": len(self._lines),
        }
