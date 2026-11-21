"""M08 Supplier / Procurement — supplier.

Purpose
-------
Supplier value object: identity, contact, business line, and credit terms.

Boundary
--------
* Reference data + validation. Money/ledger logic lives elsewhere.

Code → tests/modules/m08_supplier/test_supplier.py · 🔒 locked (M08).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine

_VALID_STATUS = {"active", "inactive", "blocked"}


class Supplier:
    def __init__(
        self,
        supplier_id: str,
        name: str,
        *,
        phone: Optional[str] = None,
        email: Optional[str] = None,
        business_line: Optional[str] = None,
        credit_days: int = 0,
        status: str = "active",
    ) -> None:
        if not supplier_id.strip():
            raise ValueError("SUP-0001: supplier_id cannot be empty")
        if not name.strip():
            raise ValueError("SUP-0002: name cannot be empty")
        if credit_days < 0:
            raise ValueError("SUP-0003: credit_days must be >= 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"SUP-0004: invalid status {status!r}")
        if business_line is not None:
            business_line = BusinessLine.parse(business_line).value
        self.supplier_id = supplier_id.strip()
        self.name = name.strip()
        self.phone = phone
        self.email = email.strip() if email else None
        self.business_line = business_line
        self.credit_days = credit_days
        self.status = status

    @property
    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "supplier_id": self.supplier_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "business_line": self.business_line,
            "credit_days": self.credit_days,
            "status": self.status,
        }
