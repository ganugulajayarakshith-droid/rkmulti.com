"""M17 Laundry Operations — garment_item.

Purpose
-------
A garment in a laundry order with service type and weight.

Boundary
--------
* Garment data. Weight uses Decimal.

Code → tests/modules/m17_laundry/test_garment_item.py · 🔒 locked (M17).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional

from modules.m17_laundry.service_type import ServiceType


class GarmentItem:
    def __init__(
        self,
        garment_id: Optional[str],
        laundry_order_id: str,
        garment_type: str,
        service_type: str,
        *,
        quantity: object = Decimal("1"),
        weight: Optional[object] = None,
    ) -> None:
        if not laundry_order_id.strip():
            raise ValueError("GI-0001: laundry_order_id cannot be empty")
        if not garment_type.strip():
            raise ValueError("GI-0002: garment_type cannot be empty")
        self.garment_id = garment_id or uuid.uuid4().hex
        self.laundry_order_id = laundry_order_id.strip()
        self.garment_type = garment_type.strip()
        self.service_type = ServiceType.parse(service_type).value
        self.quantity = Decimal(str(quantity))
        self.weight = Decimal(str(weight)) if weight is not None else None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "garment_id": self.garment_id,
            "laundry_order_id": self.laundry_order_id,
            "garment_type": self.garment_type,
            "service_type": self.service_type,
            "quantity": str(self.quantity),
            "weight": str(self.weight) if self.weight is not None else None,
        }
