"""M04 Customer Management — customer.

Purpose
-------
Customer value object: identity, contact, segment and status.

Boundary
--------
* Reference data only. Orders/credit/pricing live in their own modules.

Code → tests/modules/m04_customer/test_customer.py · 🔒 locked (M04).
"""

from __future__ import annotations

import time
import uuid
from typing import Any, Dict, Optional

from modules.m04_customer.customer_segment import CustomerSegment

_VALID_STATUS = {"active", "inactive", "blocked"}


class Customer:
    def __init__(
        self,
        customer_id: Optional[str],
        name: str,
        *,
        phone: Optional[str] = None,
        email: Optional[str] = None,
        segment: str = "household",
        status: str = "active",
        notes: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("CUS-0001: name cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"CUS-0002: invalid status {status!r}")
        self.customer_id = customer_id or uuid.uuid4().hex
        self.name = name.strip()
        self.phone = phone
        self.email = email.strip() if email else None
        self.segment = CustomerSegment.parse(segment).value
        self.status = status
        self.notes = notes
        self.created_at = time.time()

    @property
    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "segment": self.segment,
            "status": self.status,
            "notes": self.notes,
        }
