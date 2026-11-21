"""M58 Franchise Management — franchise.

Purpose
-------
A franchisee entity: identity, franchisor org, optional legal entity (M02
Company), territory, business lines, and status.

Boundary
--------
* Reference data + validation. Agreement/royalty logic lives elsewhere.

Code → tests/modules/m58_franchise/test_franchise.py · 🔒 locked (M58).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, List, Optional, Union

from modules.m02_business.business_line import BusinessLine
from modules.m02_business.company import Company

_VALID_STATUS = {"active", "inactive", "suspended", "terminated"}

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class Franchise:
    def __init__(
        self,
        franchise_id: str,
        name: str,
        *,
        company: Optional[Company] = None,
        territory_id: Optional[str] = None,
        since: Optional[DateLike] = None,
        status: str = "active",
        business_lines: Optional[List[str]] = None,
    ) -> None:
        if not franchise_id.strip():
            raise ValueError("FRA-0001: franchise_id cannot be empty")
        if not name.strip():
            raise ValueError("FRA-0002: name cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"FRA-0003: invalid status {status!r}")
        self.franchise_id = franchise_id.strip()
        self.name = name.strip()
        self.company = company
        self.territory_id = territory_id.strip() if territory_id else None
        self.since = _coerce_date(since)
        self.status = status
        self.business_lines: List[str] = []
        for line in business_lines or []:
            self.add_business_line(line)

    def add_business_line(self, value: str) -> str:
        canonical = BusinessLine.parse(value).value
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
    def is_multi_line(self) -> bool:
        return len(self.business_lines) > 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchise_id": self.franchise_id,
            "name": self.name,
            "company": self.company.to_dict() if self.company else None,
            "territory_id": self.territory_id,
            "since": self.since.isoformat() if self.since else None,
            "status": self.status,
            "business_lines": list(self.business_lines),
        }
