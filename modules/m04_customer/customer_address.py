"""M04 Customer Management — customer_address.

Purpose
-------
Delivery/billing address for a customer, with optional geo coordinates.

Boundary
--------
* Reference data only. Coordinates use Decimal.

Code → tests/modules/m04_customer/test_customer_address.py · 🔒 locked (M04).
"""

from __future__ import annotations

import re
from decimal import Decimal
from typing import Any, Dict, Optional

_PINCODE_RE = re.compile(r"^[0-9]{6}$")


class CustomerAddress:
    def __init__(
        self,
        address_id: str,
        customer_id: str,
        line1: str,
        *,
        line2: str = "",
        city: str = "",
        state: str = "",
        pincode: str = "",
        latitude: Optional[Decimal] = None,
        longitude: Optional[Decimal] = None,
        is_default: bool = False,
    ) -> None:
        if not address_id.strip():
            raise ValueError("ADDR-0001: address_id cannot be empty")
        if not customer_id.strip():
            raise ValueError("ADDR-0002: customer_id cannot be empty")
        if not line1.strip():
            raise ValueError("ADDR-0003: line1 cannot be empty")
        if pincode and not _PINCODE_RE.match(pincode.strip()):
            raise ValueError("ADDR-0004: pincode must be 6 digits")
        self.address_id = address_id.strip()
        self.customer_id = customer_id.strip()
        self.line1 = line1.strip()
        self.line2 = line2
        self.city = city
        self.state = state
        self.pincode = pincode.strip() if pincode else ""
        self.latitude = Decimal(str(latitude)) if latitude is not None else None
        self.longitude = Decimal(str(longitude)) if longitude is not None else None
        self.is_default = is_default

    @property
    def full_address(self) -> str:
        return ", ".join(
            part for part in [self.line1, self.line2, self.city, self.state, self.pincode] if part
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "address_id": self.address_id,
            "customer_id": self.customer_id,
            "line1": self.line1,
            "line2": self.line2,
            "city": self.city,
            "state": self.state,
            "pincode": self.pincode,
            "latitude": str(self.latitude) if self.latitude is not None else None,
            "longitude": str(self.longitude) if self.longitude is not None else None,
            "is_default": self.is_default,
        }
