"""M02 Business Management — branch.

Purpose
-------
A physical branch/outlet of the business: address, contact, manager, and
the business lines it operates.

Boundary
--------
* Reference data + validation. No business logic.

Code → tests/modules/m02_business/test_branch.py · 🔒 locked (M02).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine

_PINCODE_RE = re.compile(r"^[0-9]{6}$")


class Branch:
    def __init__(
        self,
        branch_code: str,
        name: str,
        *,
        address: str = "",
        city: str = "",
        state: str = "",
        pincode: str = "",
        phone: Optional[str] = None,
        manager: Optional[str] = None,
        business_lines: Optional[List[str]] = None,
        is_active: bool = True,
    ) -> None:
        if not branch_code.strip():
            raise ValueError("BR-0001: branch_code cannot be empty")
        if not name.strip():
            raise ValueError("BR-0002: name cannot be empty")
        if pincode and not _PINCODE_RE.match(pincode.strip()):
            raise ValueError("BR-0003: pincode must be 6 digits")
        self.branch_code = branch_code.strip()
        self.name = name.strip()
        self.address = address
        self.city = city
        self.state = state
        self.pincode = pincode.strip() if pincode else ""
        self.phone = phone
        self.manager = manager
        self.is_active = is_active
        self.business_lines: List[str] = []
        for line in business_lines or []:
            self.add_business_line(line)

    def add_business_line(self, value: str) -> str:
        member = BusinessLine.parse(value)
        canonical = member.value
        if canonical not in self.business_lines:
            self.business_lines.append(canonical)
        return canonical

    def remove_business_line(self, value: str) -> bool:
        member = BusinessLine.from_value(value)
        if member is None or member.value not in self.business_lines:
            return False
        self.business_lines.remove(member.value)
        return True

    @property
    def full_address(self) -> str:
        return ", ".join(
            part for part in [self.address, self.city, self.state, self.pincode] if part
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "branch_code": self.branch_code,
            "name": self.name,
            "address": self.address,
            "city": self.city,
            "state": self.state,
            "pincode": self.pincode,
            "phone": self.phone,
            "manager": self.manager,
            "is_active": self.is_active,
            "business_lines": list(self.business_lines),
        }
