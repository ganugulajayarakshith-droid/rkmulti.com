"""M18 Quality & Food Safety — recall_record.

Purpose
-------
A product recall record tied to a batch.

Boundary
--------
* Recall data.

Code → tests/modules/m18_quality/test_recall_record.py · 🔒 locked (M18).
"""

from __future__ import annotations

from typing import Any, Dict

_VALID_STATUS = {"open", "closed"}


class RecallRecord:
    def __init__(self, recall_id: str, batch_id: str, reason: str, *, status: str = "open") -> None:
        if not recall_id.strip():
            raise ValueError("RR-0001: recall_id cannot be empty")
        if not batch_id.strip():
            raise ValueError("RR-0002: batch_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"RR-0003: invalid status {status!r}")
        self.recall_id = recall_id.strip()
        self.batch_id = batch_id.strip()
        self.reason = reason
        self.status = status

    def close(self) -> None:
        self.status = "closed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "recall_id": self.recall_id,
            "batch_id": self.batch_id,
            "reason": self.reason,
            "status": self.status,
        }
