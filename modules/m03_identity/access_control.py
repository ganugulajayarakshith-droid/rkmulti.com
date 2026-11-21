"""M03 Identity & Access — access_control.

Purpose
-------
Role-based access control: maps users to roles, aggregates permissions,
and answers "does this user have permission X?".

Boundary
--------
* Authorization decision logic. Enforcement by callers.

Code → tests/modules/m03_identity/test_access_control.py · 🔒 locked (M03).
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Set

from modules.m03_identity.role import Role


class AccessControl:
    def __init__(self) -> None:
        self._roles: Dict[str, Role] = {}
        self._user_roles: Dict[str, Set[str]] = {}

    def register_role(self, role: Role) -> None:
        self._roles[role.name] = role

    def assign_role(self, user_id: str, role_name: str) -> bool:
        role_name = role_name.strip().lower()
        if role_name not in self._roles:
            return False
        self._user_roles.setdefault(user_id, set()).add(role_name)
        return True

    def revoke_role(self, user_id: str, role_name: str) -> bool:
        roles = self._user_roles.get(user_id)
        if not roles:
            return False
        role_name = role_name.strip().lower()
        if role_name in roles:
            roles.remove(role_name)
            return True
        return False

    def roles_for(self, user_id: str) -> Set[str]:
        return set(self._user_roles.get(user_id, set()))

    def permissions_for(self, user_id: str) -> Set[str]:
        permissions: Set[str] = set()
        for role_name in self._user_roles.get(user_id, set()):
            role = self._roles.get(role_name)
            if role:
                permissions |= role.permission_names()
        return permissions

    def has_permission(self, user_id: str, permission_name: str) -> bool:
        return permission_name.strip().lower() in self.permissions_for(user_id)

    def has_all(self, user_id: str, permission_names: Iterable[str]) -> bool:
        return all(self.has_permission(user_id, p) for p in permission_names)

    def has_any(self, user_id: str, permission_names: Iterable[str]) -> bool:
        return any(self.has_permission(user_id, p) for p in permission_names)

    def user_ids(self) -> List[str]:
        return sorted(self._user_roles)
