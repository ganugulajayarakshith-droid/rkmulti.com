"""M03 Identity & Access — role.

Purpose
-------
A role is a named collection of permissions (e.g. "cashier", "manager").

Boundary
--------
* Reference data only. Authorization decisions live in access_control.

Code → tests/modules/m03_identity/test_role.py · 🔒 locked (M03).
"""

from __future__ import annotations

from typing import Iterable, Optional, Set

from modules.m03_identity.permission import Permission


class Role:
    def __init__(self, name: str, description: str = "", permissions: Optional[Iterable[str]] = None) -> None:
        if not name.strip():
            raise ValueError("ROLE-0001: role name cannot be empty")
        self.name = name.strip().lower()
        self.description = description
        self.permissions: Set[Permission] = set()
        for perm in permissions or []:
            self.add_permission(perm)

    def add_permission(self, permission: str) -> Permission:
        perm = Permission(permission)
        self.permissions.add(perm)
        return perm

    def remove_permission(self, permission: str) -> bool:
        perm = Permission(permission)
        if perm in self.permissions:
            self.permissions.remove(perm)
            return True
        return False

    def has_permission(self, permission: str) -> bool:
        return Permission(permission) in self.permissions

    def permission_names(self) -> Set[str]:
        return {p.name for p in self.permissions}

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Role) and self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)

    def __repr__(self) -> str:
        return f"Role({self.name!r})"
