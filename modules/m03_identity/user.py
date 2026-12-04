"""M03 Identity & Access — user.

Purpose
-------
User identity value object: username, email, password hash, status, and
assigned roles.

Boundary
--------
* Identity data only. Password hashing/session logic lives elsewhere.

Code → tests/modules/m03_identity/test_user.py · 🔒 locked (M03).
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, Optional, Set

_VALID_STATUS = {"active", "inactive", "locked"}


class User:
    def __init__(
        self,
        user_id: str,
        username: str,
        *,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        customer_id: Optional[str] = None,
        hashed_password: Optional[str] = None,
        status: str = "active",
        roles: Optional[Iterable[str]] = None,
    ) -> None:
        if not user_id.strip():
            raise ValueError("USR-0001: user_id cannot be empty")
        if not username.strip():
            raise ValueError("USR-0002: username cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"USR-0003: invalid status {status!r}")
        self.user_id = user_id.strip()
        self.username = username.strip()
        self.email = email.strip() if email else None
        self.phone = phone.strip() if phone else None
        self.customer_id = customer_id.strip() if customer_id else None
        self.hashed_password = hashed_password
        self.status = status
        self.roles: Set[str] = set()
        for role in roles or []:
            self.add_role(role)

    def add_role(self, role: str) -> None:
        self.roles.add(role.strip().lower())

    def remove_role(self, role: str) -> bool:
        role = role.strip().lower()
        if role in self.roles:
            self.roles.remove(role)
            return True
        return False

    def has_role(self, role: str) -> bool:
        return role.strip().lower() in self.roles

    @property
    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "phone": self.phone,
            "customer_id": self.customer_id,
            "status": self.status,
            "roles": sorted(self.roles),
        }
