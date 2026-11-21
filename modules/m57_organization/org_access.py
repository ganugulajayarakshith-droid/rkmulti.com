"""M57 Organization & Branch Engine — org_access.

Purpose
-------
Scoped role-based access control: assigns M03 roles/permissions to users and
limits them to a single organizational unit (scope).

Boundary
--------
* Authorization decisions within a scope. Role/permission storage delegates to
  M03 AccessControl.

Code → tests/modules/m57_organization/test_org_access.py · 🔒 locked (M57).
"""

from __future__ import annotations

from typing import Dict, Iterable, Optional, Set

from modules.m03_identity.access_control import AccessControl
from modules.m03_identity.role import Role


class OrgAccess:
    def __init__(self, access_control: Optional[AccessControl] = None) -> None:
        self._access_control = access_control or AccessControl()
        self._scope: Dict[str, str] = {}

    def register_role(self, role: Role) -> None:
        self._access_control.register_role(role)

    def assign_role(self, user_id: str, role_name: str, *, org_unit_id: Optional[str] = None) -> bool:
        ok = self._access_control.assign_role(user_id, role_name)
        if ok and org_unit_id is not None:
            self._scope[user_id] = org_unit_id.strip()
        return ok

    def revoke_role(self, user_id: str, role_name: str) -> bool:
        return self._access_control.revoke_role(user_id, role_name)

    def set_scope(self, user_id: str, org_unit_id: str) -> None:
        if not org_unit_id.strip():
            raise ValueError("OA-0001: org_unit_id cannot be empty")
        self._scope[user_id] = org_unit_id.strip()

    def scope_for(self, user_id: str) -> Optional[str]:
        return self._scope.get(user_id)

    def roles_for(self, user_id: str) -> Set[str]:
        return self._access_control.roles_for(user_id)

    def permissions_for(self, user_id: str) -> Set[str]:
        return self._access_control.permissions_for(user_id)

    def has_permission(self, user_id: str, permission: str, *, org_unit_id: Optional[str] = None) -> bool:
        if not self._access_control.has_permission(user_id, permission):
            return False
        if org_unit_id is None:
            return True
        scope = self._scope.get(user_id)
        return scope is None or scope == org_unit_id.strip()

    def has_all(self, user_id: str, permissions: Iterable[str], *, org_unit_id: Optional[str] = None) -> bool:
        return all(self.has_permission(user_id, perm, org_unit_id=org_unit_id) for perm in permissions)

    def has_any(self, user_id: str, permissions: Iterable[str], *, org_unit_id: Optional[str] = None) -> bool:
        return any(self.has_permission(user_id, perm, org_unit_id=org_unit_id) for perm in permissions)
