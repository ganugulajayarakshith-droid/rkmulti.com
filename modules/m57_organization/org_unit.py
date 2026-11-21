"""M57 Organization & Branch Engine — org_unit.

Purpose
-------
A node in the organization tree: HQ, region, zone, area, branch, warehouse,
or plant. Branch nodes can embed an M02 ``Branch`` for physical-address detail.

Boundary
--------
* Reference data + light validation. Tree wiring lives in org_hierarchy.

Code → tests/modules/m57_organization/test_org_unit.py · 🔒 locked (M57).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m02_business.branch import Branch
from modules.m02_business.business_line import BusinessLine

_VALID_UNIT_TYPES = {"hq", "region", "zone", "area", "branch", "warehouse", "plant", "franchise"}


class OrgUnit:
    def __init__(
        self,
        org_unit_id: str,
        name: str,
        *,
        unit_type: str = "branch",
        parent_id: Optional[str] = None,
        branch: Optional[Branch] = None,
        manager: Optional[str] = None,
        business_lines: Optional[List[str]] = None,
        is_active: bool = True,
    ) -> None:
        if not org_unit_id.strip():
            raise ValueError("OU-0001: org_unit_id cannot be empty")
        if not name.strip():
            raise ValueError("OU-0002: name cannot be empty")
        if unit_type not in _VALID_UNIT_TYPES:
            raise ValueError(f"OU-0003: invalid unit_type {unit_type!r}")
        self.org_unit_id = org_unit_id.strip()
        self.name = name.strip()
        self.unit_type = unit_type
        self.parent_id = parent_id.strip() if parent_id else None
        self.branch = branch
        self.manager = manager.strip() if manager else None
        self.business_lines: List[str] = []
        for line in business_lines or []:
            self.add_business_line(line)
        self.is_active = is_active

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
    def is_branch(self) -> bool:
        return self.unit_type == "branch"

    @property
    def branch_code(self) -> Optional[str]:
        return self.branch.branch_code if self.branch else None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "org_unit_id": self.org_unit_id,
            "name": self.name,
            "unit_type": self.unit_type,
            "parent_id": self.parent_id,
            "branch": self.branch.to_dict() if self.branch else None,
            "manager": self.manager,
            "business_lines": list(self.business_lines),
            "is_active": self.is_active,
        }
