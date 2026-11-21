"""M45 Document — document_retention.

Purpose
-------
Determines retention periods per document category and whether a document is
due for review/deletion on a given date.

Boundary
--------
* Retention policy math only. No deletion performed here.

Code → tests/modules/m45_document_report/test_document_retention.py · 🔒 locked (M45).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional

DEFAULT_RETENTION_DAYS = 365


class DocumentRetention:
    """Category-based retention policy."""

    def __init__(self, policies: Optional[Dict[str, int]] = None) -> None:
        self._policies: Dict[str, int] = {}
        for category, days in (policies or {}).items():
            if days <= 0:
                raise ValueError(f"RET-0001: retention days must be positive for {category!r}")
            self._policies[category.strip()] = days

    def retention_days(self, category: str) -> int:
        return self._policies.get(category.strip(), DEFAULT_RETENTION_DAYS)

    def due_date(self, created_at: dt.date, category: str = "general") -> dt.date:
        return created_at + dt.timedelta(days=self.retention_days(category))

    def is_due(self, created_at: dt.date, today: dt.date, category: str = "general") -> bool:
        if today < created_at:
            raise ValueError("RET-0002: today cannot be before created_at")
        return today >= self.due_date(created_at, category)

    def to_dict(self) -> Dict[str, Any]:
        return {"policies": dict(self._policies), "default_days": DEFAULT_RETENTION_DAYS}

    def __len__(self) -> int:
        return len(self._policies)
