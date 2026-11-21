"""M03 Identity & Access — staff_account.

Purpose
-------
Staff account linking a user identity to a role, branch, and business
line (owner-side workers, managers, delivery staff).

Boundary
--------
* Reference data only. Payroll/attendance live in M22/M23.

Code → tests/modules/m03_identity/test_staff_account.py · 🔒 locked (M03).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class StaffAccount:
    def __init__(
        self,
        account_id: str,
        user_id: str,
        *,
        employee_name: Optional[str] = None,
        business_line: Optional[str] = None,
        branch_code: Optional[str] = None,
        role: Optional[str] = None,
        is_active: bool = True,
    ) -> None:
        if not account_id.strip():
            raise ValueError("STAFF-0001: account_id cannot be empty")
        if not user_id.strip():
            raise ValueError("STAFF-0002: user_id cannot be empty")
        self.account_id = account_id.strip()
        self.user_id = user_id.strip()
        self.employee_name = employee_name
        self.business_line = business_line
        self.branch_code = branch_code
        self.role = role
        self.is_active = is_active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "account_id": self.account_id,
            "user_id": self.user_id,
            "employee_name": self.employee_name,
            "business_line": self.business_line,
            "branch_code": self.branch_code,
            "role": self.role,
            "is_active": self.is_active,
        }
