"""M22 Worker / Staff — worker_task.

Purpose
-------
A task assigned to a worker with status.

Boundary
--------
* Task data.

Code → tests/modules/m22_worker/test_worker_task.py · 🔒 locked (M22).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_VALID_STATUS = {"assigned", "in_progress", "completed", "cancelled"}


class WorkerTask:
    def __init__(self, task_id: Optional[str], employee_id: str, description: str, *, status: str = "assigned") -> None:
        if not employee_id.strip():
            raise ValueError("WT-0001: employee_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"WT-0002: invalid status {status!r}")
        self.task_id = task_id or uuid.uuid4().hex
        self.employee_id = employee_id.strip()
        self.description = description
        self.status = status

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"WT-0003: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "task_id": self.task_id,
            "employee_id": self.employee_id,
            "description": self.description,
            "status": self.status,
        }
