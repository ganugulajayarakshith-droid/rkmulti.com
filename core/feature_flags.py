"""M01 Core Kernel — feature_flags.

Purpose
-------
Feature-flag store supporting enable/disable, percentage rollout, and
allowlists keyed by user_id or business_line.

Boundary
--------
* Flag evaluation only. No business logic.

Code → tests/core/test_feature_flags.py · 🔒 locked (M01).
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class _Flag:
    name: str
    enabled: bool = True
    rollout: int = 100
    allowed_users: Optional[List[str]] = None
    allowed_business_lines: Optional[List[str]] = None


class FeatureFlags:
    def __init__(self) -> None:
        self._flags: Dict[str, _Flag] = {}

    def add(
        self,
        name: str,
        enabled: bool = True,
        *,
        rollout: int = 100,
        allowed_users: Optional[List[str]] = None,
        allowed_business_lines: Optional[List[str]] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("FF-0001: flag name cannot be empty")
        if not 0 <= rollout <= 100:
            raise ValueError("FF-0002: rollout must be between 0 and 100")
        self._flags[name] = _Flag(
            name=name,
            enabled=enabled,
            rollout=rollout,
            allowed_users=allowed_users,
            allowed_business_lines=allowed_business_lines,
        )

    def is_enabled(
        self,
        name: str,
        *,
        user_id: Optional[str] = None,
        business_line: Optional[str] = None,
    ) -> bool:
        flag = self._flags.get(name)
        if flag is None:
            return False
        if not flag.enabled:
            return False
        if flag.allowed_users is not None and user_id not in flag.allowed_users:
            return False
        if (
            flag.allowed_business_lines is not None
            and business_line not in flag.allowed_business_lines
        ):
            return False
        if flag.rollout >= 100:
            return True
        if user_id is None:
            return False
        bucket = int(hashlib.md5(user_id.encode("utf-8")).hexdigest(), 16) % 100
        return bucket < flag.rollout

    def enable(self, name: str) -> bool:
        flag = self._flags.get(name)
        if flag is None:
            return False
        flag.enabled = True
        return True

    def disable(self, name: str) -> bool:
        flag = self._flags.get(name)
        if flag is None:
            return False
        flag.enabled = False
        return True

    def set_rollout(self, name: str, percent: int) -> bool:
        flag = self._flags.get(name)
        if flag is None or not 0 <= percent <= 100:
            return False
        flag.rollout = percent
        return True

    def list_flags(self) -> Dict[str, bool]:
        return {name: flag.enabled for name, flag in self._flags.items()}

    def has(self, name: str) -> bool:
        return name in self._flags

    def __len__(self) -> int:
        return len(self._flags)
