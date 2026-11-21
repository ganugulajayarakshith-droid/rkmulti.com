"""M20 Delivery & Pickup — pickup_request.

Purpose
-------
A pickup request (laundry pickup, can return).

Boundary
--------
* Pickup data + status.

Code → tests/modules/m20_delivery/test_pickup_request.py · 🔒 locked (M20).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_VALID_STATUS = {"requested", "scheduled", "completed", "cancelled"}


class PickupRequest:
    def __init__(self, pickup_id: Optional[str], customer_id: str, *, address: str = "", status: str = "requested") -> None:
        if not customer_id.strip():
            raise ValueError("PR-0001: customer_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"PR-0002: invalid status {status!r}")
        self.pickup_id = pickup_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.address = address
        self.status = status

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"PR-0003: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "pickup_id": self.pickup_id,
            "customer_id": self.customer_id,
            "address": self.address,
            "status": self.status,
        }
