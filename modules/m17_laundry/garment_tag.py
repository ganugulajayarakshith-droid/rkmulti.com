"""M17 Laundry Operations — garment_tag.

Purpose
-------
A physical tag attached to a garment for lost-item prevention.

Boundary
--------
* Tag data + status.

Code → tests/modules/m17_laundry/test_garment_tag.py · 🔒 locked (M17).
"""

from __future__ import annotations

from typing import Any, Dict

_VALID_STATUS = {"issued", "attached", "returned", "lost"}


class GarmentTag:
    def __init__(self, tag_id: str, garment_id: str, *, status: str = "issued") -> None:
        if not tag_id.strip():
            raise ValueError("GT-0001: tag_id cannot be empty")
        if not garment_id.strip():
            raise ValueError("GT-0002: garment_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"GT-0003: invalid status {status!r}")
        self.tag_id = tag_id.strip()
        self.garment_id = garment_id.strip()
        self.status = status

    def mark(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"GT-0004: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "tag_id": self.tag_id,
            "garment_id": self.garment_id,
            "status": self.status,
        }
