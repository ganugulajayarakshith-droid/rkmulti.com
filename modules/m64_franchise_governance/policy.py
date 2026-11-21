"""M64 Franchise Governance — policy.

Purpose
-------
A governance policy document: category, version, content, mandatory flag, and
status.

Boundary
--------
* Reference data + version bumping. Registry lives in policy_library.

Code → tests/modules/m64_franchise_governance/test_policy.py · 🔒 locked (M64).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

_VALID_STATUS = {"draft", "active", "retired"}
_VALID_CATEGORIES = {"operations", "finance", "quality", "safety", "data", "brand"}


class Policy:
    def __init__(
        self,
        policy_id: str,
        title: str,
        *,
        category: str = "operations",
        version: str = "1.0",
        content: str = "",
        status: str = "draft",
        mandatory: bool = False,
        owner: Optional[str] = None,
    ) -> None:
        if not policy_id.strip():
            raise ValueError("POL-0001: policy_id cannot be empty")
        if not title.strip():
            raise ValueError("POL-0002: title cannot be empty")
        if category not in _VALID_CATEGORIES:
            raise ValueError(f"POL-0003: invalid category {category!r}")
        if status not in _VALID_STATUS:
            raise ValueError(f"POL-0004: invalid status {status!r}")
        if not version.strip():
            raise ValueError("POL-0005: version cannot be empty")
        self.policy_id = policy_id.strip()
        self.title = title.strip()
        self.category = category
        self.version = version.strip()
        self.content = content
        self.status = status
        self.mandatory = mandatory
        self.owner = owner.strip() if owner else None

    def bump_version(self) -> str:
        parts = self.version.rsplit(".", 1)
        if len(parts) == 2 and parts[1].isdigit():
            self.version = f"{parts[0]}.{int(parts[1]) + 1}"
        elif parts[0].isdigit():
            self.version = str(int(parts[0]) + 1)
        else:
            self.version = f"{self.version}.1"
        return self.version

    def to_dict(self) -> Dict[str, Any]:
        return {
            "policy_id": self.policy_id,
            "title": self.title,
            "category": self.category,
            "version": self.version,
            "content": self.content,
            "status": self.status,
            "mandatory": self.mandatory,
            "owner": self.owner,
        }
