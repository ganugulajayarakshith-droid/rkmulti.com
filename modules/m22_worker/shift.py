"""M22 Worker / Staff — shift.

Purpose
-------
A work shift with start/end times.

Boundary
--------
* Shift data.

Code → tests/modules/m22_worker/test_shift.py · 🔒 locked (M22).
"""

from __future__ import annotations

from typing import Any, Dict


class Shift:
    def __init__(self, shift_id: str, name: str, *, start_time: str = "09:00", end_time: str = "17:00") -> None:
        if not shift_id.strip():
            raise ValueError("SHIFT-0001: shift_id cannot be empty")
        if not name.strip():
            raise ValueError("SHIFT-0002: name cannot be empty")
        self.shift_id = shift_id.strip()
        self.name = name.strip()
        self.start_time = start_time
        self.end_time = end_time

    def to_dict(self) -> Dict[str, Any]:
        return {
            "shift_id": self.shift_id,
            "name": self.name,
            "start_time": self.start_time,
            "end_time": self.end_time,
        }
