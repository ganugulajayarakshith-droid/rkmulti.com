"""M19 Returnable Assets — asset_issue.

Purpose
-------
Issues returnable assets to a customer with a deposit.

Boundary
--------
* Issue data. Money/quantity use Decimal.

Code → tests/modules/m19_returnables/test_asset_issue.py · 🔒 locked (M19).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

from modules.m19_returnables.asset_type import AssetType


class AssetIssue:
    def __init__(self, issue_id: Optional[str], customer_id: str, asset_type: str, quantity: object, *, deposit_per_unit: object = Decimal("0")) -> None:
        if not customer_id.strip():
            raise ValueError("AI-0001: customer_id cannot be empty")
        qty = Decimal(str(quantity))
        deposit = Decimal(str(deposit_per_unit))
        if qty < 0 or deposit < 0:
            raise ValueError("AI-0002: values must be >= 0")
        self.issue_id = issue_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.asset_type = AssetType.parse(asset_type).value
        self.quantity = qty
        self.deposit_per_unit = deposit

    @property
    def deposit_total(self) -> Decimal:
        return self.quantity * self.deposit_per_unit

    def to_dict(self) -> Dict[str, Any]:
        return {
            "issue_id": self.issue_id,
            "customer_id": self.customer_id,
            "asset_type": self.asset_type,
            "quantity": str(self.quantity),
            "deposit_total": str(self.deposit_total),
        }
