"""M47 Equipment — service_schedule.

Purpose
-------
Recurring service schedule for equipment: next due date and overdue checks.

Boundary
--------
* Schedule math only. Actual service logs live in machine_log.

Code → tests/modules/m47_equipment/test_service_schedule.py · 🔒 locked (M47).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional


class ServiceSchedule:
    """Interval-based equipment service schedule."""

    def __init__(self, equipment_id: str, interval_days: int, *, last_service: Optional[dt.date] = None) -> None:
        if not equipment_id.strip():
            raise ValueError("SVC-0001: equipment_id cannot be empty")
        if interval_days <= 0:
            raise ValueError("SVC-0002: interval_days must be positive")
        self.equipment_id = equipment_id.strip()
        self.interval_days = interval_days
        self.last_service = last_service

    def next_due(self) -> Optional[dt.date]:
        if self.last_service is None:
            return None
        return self.last_service + dt.timedelta(days=self.interval_days)

    def is_due(self, on: dt.date) -> bool:
        due = self.next_due()
        return due is not None and on >= due

    def days_overdue(self, on: dt.date) -> int:
        due = self.next_due()
        if due is None or on < due:
            return 0
        return (on - due).days

    def record_service(self, on: dt.date) -> None:
        self.last_service = on

    def to_dict(self) -> Dict[str, Any]:
        return {
            "equipment_id": self.equipment_id,
            "interval_days": self.interval_days,
            "last_service": self.last_service.isoformat() if self.last_service else None,
            "next_due": self.next_due().isoformat() if self.next_due() else None,
        }
