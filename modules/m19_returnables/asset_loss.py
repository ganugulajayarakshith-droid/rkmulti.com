"""M19 Returnable Assets — asset_loss.

Purpose
-------
Records lost/damaged returnable assets.

Boundary
--------
* Loss data. Quantity uses Decimal.

Code → tests/modules/m19_returnables/test_asset_loss.py · 🔒 locked (M19).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

from modules.m19_returnables.asset_type import AssetType


class AssetLoss:
    def __init__(self, loss_id: Optional[str], asset_type: str, quantity: object, *, reason: str = "") -> None:
        qty = Decimal(str(quantity))
        if qty < 0:
            raise ValueError("AL-0001: quantity must be >= 0")
        self.loss_id = loss_id or uuid.uuid4().hex
        self.asset_type = AssetType.parse(asset_type).value
        self.quantity = qty
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {
            "loss_id": self.loss_id,
            "asset_type": self.asset_type,
            "quantity": str(self.quantity),
            "reason": self.reason,
        }
