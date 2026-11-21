"""M59 Central Operations — sop.

Purpose
-------
A Standard Operating Procedure document: category, version, content, owner,
and status.

Boundary
--------
* Reference data + version bumping. Rendering/storage lives in sop_library.

Code → tests/modules/m59_central_operations/test_sop.py · 🔒 locked (M59).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

_VALID_STATUS = {"draft", "active", "retired"}
_VALID_CATEGORIES = {"operations", "quality", "safety", "finance", "hr", "it", "marketing"}


class Sop:
    def __init__(
        self,
        sop_id: str,
        title: str,
        *,
        category: str = "operations",
        version: str = "1.0",
        content: str = "",
        status: str = "draft",
        owner: Optional[str] = None,
    ) -> None:
        if not sop_id.strip():
            raise ValueError("SOP-0001: sop_id cannot be empty")
        if not title.strip():
            raise ValueError("SOP-0002: title cannot be empty")
        if category not in _VALID_CATEGORIES:
            raise ValueError(f"SOP-0003: invalid category {category!r}")
        if status not in _VALID_STATUS:
            raise ValueError(f"SOP-0004: invalid status {status!r}")
        if not version.strip():
            raise ValueError("SOP-0005: version cannot be empty")
        self.sop_id = sop_id.strip()
        self.title = title.strip()
        self.category = category
        self.version = version.strip()
        self.content = content
        self.status = status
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
            "sop_id": self.sop_id,
            "title": self.title,
            "category": self.category,
            "version": self.version,
            "content": self.content,
            "status": self.status,
            "owner": self.owner,
        }
