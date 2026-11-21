"""M22 Worker / Staff — worker_performance.

Purpose
-------
Tracks a worker's completed tasks and rating.

Boundary
--------
* Performance metrics.

Code → tests/modules/m22_worker/test_worker_performance.py · 🔒 locked (M22).
"""

from __future__ import annotations

from typing import Any, Dict


class WorkerPerformance:
    def __init__(self, employee_id: str) -> None:
        if not employee_id.strip():
            raise ValueError("WP-0001: employee_id cannot be empty")
        self.employee_id = employee_id.strip()
        self.tasks_completed = 0
        self.rating = 0.0

    def record_task_completed(self) -> None:
        self.tasks_completed += 1

    def set_rating(self, rating: float) -> None:
        if not 0 <= rating <= 5:
            raise ValueError("WP-0002: rating must be between 0 and 5")
        self.rating = rating

    def to_dict(self) -> Dict[str, Any]:
        return {
            "employee_id": self.employee_id,
            "tasks_completed": self.tasks_completed,
            "rating": self.rating,
        }
