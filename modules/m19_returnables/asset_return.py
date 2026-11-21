"""M19 Returnable Assets — asset_return.

Purpose
-------
Records returned assets with refund.

Boundary
--------
* Return data. Money/quantity use Decimal.

Code → tests/modules/m19_returnables/test_asset_return.py · 🔒 locked (M19).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional


class AssetReturn:
    def __init__(self, return_id: Optional[str], issue_id: str, *, quantity: object, refund_per_unit: object = Decimal("0")) -> None:
        if not issue_id.strip():
            raise ValueError("AR-0001: issue_id cannot be empty")
        qty = Decimal(str(quantity))
        refund = Decimal(str(refund_per_unit))
        if qty < 0 or refund < 0:
            raise ValueError("AR-0002: values must be >= 0")
        self.return_id = return_id or uuid.uuid4().hex
        self.issue_id = issue_id.strip()
        self.quantity = qty
        self.refund_per_unit = refund

    @property
    def refund_total(self) -> Decimal:
        return self.quantity * self.refund_per_unit

    def to_dict(self) -> Dict[str, Any]:
        return {
            "return_id": self.return_id,
            "issue_id": self.issue_id,
            "quantity": str(self.quantity),
            "refund_total": str(self.refund_total),
        }
