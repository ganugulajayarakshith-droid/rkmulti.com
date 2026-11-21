"""M57 Organization & Branch Engine — organization.

Purpose
-------
Top-level organization entity that owns a network of branches and, optionally,
franchisees. Reuses M02 ``Company`` for legal-entity details and ``BusinessLine``
for the lines the organization operates.

Boundary
--------
* Reference data + light validation. No pricing/stock/process logic.

Code → tests/modules/m57_organization/test_organization.py · 🔒 locked (M57).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m02_business.company import Company

_VALID_STATUS = {"active", "inactive", "suspended"}
_VALID_TYPES = {"single_branch", "multi_branch", "franchise", "cooperative", "holding"}


class Organization:
    def __init__(
        self,
        organization_id: str,
        name: str,
        *,
        company: Optional[Company] = None,
        organization_type: str = "multi_branch",
        currency: str = "INR",
        status: str = "active",
        headquarters: Optional[str] = None,
        business_lines: Optional[List[str]] = None,
    ) -> None:
        if not organization_id.strip():
            raise ValueError("ORG-0001: organization_id cannot be empty")
        if not name.strip():
            raise ValueError("ORG-0002: name cannot be empty")
        if organization_type not in _VALID_TYPES:
            raise ValueError(f"ORG-0003: invalid organization_type {organization_type!r}")
        if status not in _VALID_STATUS:
            raise ValueError(f"ORG-0004: invalid status {status!r}")
        currency = currency.strip().upper()
        if len(currency) != 3:
            raise ValueError("ORG-0005: currency must be a 3-letter code")
        self.organization_id = organization_id.strip()
        self.name = name.strip()
        self.company = company
        self.organization_type = organization_type
        self.currency = currency
        self.status = status
        self.headquarters = headquarters.strip() if headquarters else None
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
    def is_active(self) -> bool:
        return self.status == "active"

    @property
    def is_multi_branch(self) -> bool:
        return self.organization_type in {"multi_branch", "franchise", "holding"}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "organization_id": self.organization_id,
            "name": self.name,
            "company": self.company.to_dict() if self.company else None,
            "organization_type": self.organization_type,
            "currency": self.currency,
            "status": self.status,
            "headquarters": self.headquarters,
            "business_lines": list(self.business_lines),
        }
