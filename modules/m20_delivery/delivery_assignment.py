"""M20 Delivery & Pickup — delivery_assignment.

Purpose
-------
Assigns a delivery to a driver.

Boundary
--------
* Assignment data.

Code → tests/modules/m20_delivery/test_delivery_assignment.py · 🔒 locked (M20).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional


class DeliveryAssignment:
    def __init__(self, assignment_id: Optional[str], delivery_id: str, driver_id: str) -> None:
        if not delivery_id.strip():
            raise ValueError("DAS-0001: delivery_id cannot be empty")
        if not driver_id.strip():
            raise ValueError("DAS-0002: driver_id cannot be empty")
        self.assignment_id = assignment_id or uuid.uuid4().hex
        self.delivery_id = delivery_id.strip()
        self.driver_id = driver_id.strip()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "assignment_id": self.assignment_id,
            "delivery_id": self.delivery_id,
            "driver_id": self.driver_id,
        }
