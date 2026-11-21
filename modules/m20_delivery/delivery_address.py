"""M20 Delivery & Pickup — delivery_address.

Purpose
-------
A delivery address with optional geo coordinates.

Boundary
--------
* Address data. Coordinates use Decimal.

Code → tests/modules/m20_delivery/test_delivery_address.py · 🔒 locked (M20).
"""

from __future__ import annotations

import re
from decimal import Decimal
from typing import Any, Dict, Optional

_PINCODE_RE = re.compile(r"^[0-9]{6}$")


class DeliveryAddress:
    def __init__(self, address_id: str, customer_id: str, line1: str, *, city: str = "", state: str = "", pincode: str = "", latitude: object = None, longitude: object = None) -> None:
        if not address_id.strip():
            raise ValueError("DA-0001: address_id cannot be empty")
        if not line1.strip():
            raise ValueError("DA-0002: line1 cannot be empty")
        if pincode and not _PINCODE_RE.match(pincode.strip()):
            raise ValueError("DA-0003: pincode must be 6 digits")
        self.address_id = address_id.strip()
        self.customer_id = customer_id
        self.line1 = line1.strip()
        self.city = city
        self.state = state
        self.pincode = pincode.strip() if pincode else ""
        self.latitude = Decimal(str(latitude)) if latitude is not None else None
        self.longitude = Decimal(str(longitude)) if longitude is not None else None

    @property
    def full_address(self) -> str:
        return ", ".join(p for p in [self.line1, self.city, self.state, self.pincode] if p)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "address_id": self.address_id,
            "customer_id": self.customer_id,
            "line1": self.line1,
            "city": self.city,
            "state": self.state,
            "pincode": self.pincode,
        }
