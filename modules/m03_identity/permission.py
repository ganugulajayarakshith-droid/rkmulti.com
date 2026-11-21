"""M03 Identity & Access — permission.

Purpose
-------
Permission value object. A permission is named ``resource:action`` (e.g.
``order:create``) and is the atomic unit checked by access_control.

Boundary
--------
* Reference data only. No auth/authorization logic here.

Code → tests/modules/m03_identity/test_permission.py · 🔒 locked (M03).
"""

from __future__ import annotations

from typing import Optional


class Permission:
    def __init__(self, name: str) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("PERM-0001: permission name cannot be empty")
        self.name = name.strip().lower()
        parts = self.name.split(":", 1)
        self.resource = parts[0]
        self.action: Optional[str] = parts[1] if len(parts) == 2 else None

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Permission):
            return self.name == other.name
        if isinstance(other, str):
            return self.name == other.strip().lower()
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.name)

    def __repr__(self) -> str:
        return f"Permission({self.name!r})"

    def __str__(self) -> str:
        return self.name
