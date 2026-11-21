"""M48 Alert — alert_priority.

Purpose
-------
Priority levels for alerts with a rank used for ordering.

Boundary
--------
* Priority value + ordering only.

Code → tests/modules/m48_alert/test_alert_priority.py · 🔒 locked (M48).
"""

from __future__ import annotations

from typing import Any, Dict

_RANKS = {"low": 1, "medium": 2, "high": 3, "critical": 4}


class AlertPriority:
    """An alert priority level."""

    def __init__(self, level: str) -> None:
        if level not in _RANKS:
            raise ValueError(f"ALP-0001: invalid priority {level!r}")
        self.level = level
        self.rank = _RANKS[level]

    @classmethod
    def is_valid(cls, level: str) -> bool:
        return level in _RANKS

    def __lt__(self, other: "AlertPriority") -> bool:
        return self.rank < other.rank

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlertPriority):
            return NotImplemented
        return self.level == other.level

    def to_dict(self) -> Dict[str, Any]:
        return {"level": self.level, "rank": self.rank}
