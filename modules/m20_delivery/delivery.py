"""M20 Delivery & Pickup — delivery.

Purpose
-------
A delivery tied to an order, address, and status.

Boundary
--------
* Delivery data + status.

Code → tests/modules/m20_delivery/test_delivery.py · 🔒 locked (M20).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m20_delivery.delivery_status import DeliveryStatus


class Delivery:
    def __init__(self, delivery_id: Optional[str], order_id: str, customer_id: str, *, address: Optional[DeliveryAddress] = None, status: str = "pending") -> None:
        if not order_id.strip():
            raise ValueError("DEL-0001: order_id cannot be empty")
        if not customer_id.strip():
            raise ValueError("DEL-0002: customer_id cannot be empty")
        self.delivery_id = delivery_id or uuid.uuid4().hex
        self.order_id = order_id.strip()
        self.customer_id = customer_id.strip()
        self.address = address
        self.status = DeliveryStatus.parse(status).value

    def set_status(self, status: str) -> None:
        self.status = DeliveryStatus.parse(status).value

    def to_dict(self) -> Dict[str, Any]:
        return {
            "delivery_id": self.delivery_id,
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "status": self.status,
        }
