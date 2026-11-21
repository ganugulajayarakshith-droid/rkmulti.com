"""M47 Equipment — calibration_record.

Purpose
-------
Calibration record for a measuring instrument (scale): result, next due date,
and validity.

Boundary
--------
* Calibration record only. No weighing logic (see M10).

Code → tests/modules/m47_equipment/test_calibration_record.py · 🔒 locked (M47).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

_RESULTS = {"pass", "fail"}


class CalibrationRecord:
    """Calibration result for an instrument."""

    def __init__(
        self,
        equipment_id: str,
        result: str,
        *,
        calibrated_on: Optional[dt.date] = None,
        valid_days: int = 180,
    ) -> None:
        if not equipment_id.strip():
            raise ValueError("CAL-0001: equipment_id cannot be empty")
        if result not in _RESULTS:
            raise ValueError(f"CAL-0002: invalid result {result!r}")
        if valid_days <= 0:
            raise ValueError("CAL-0003: valid_days must be positive")
        self.record_id = uuid.uuid4().hex
        self.equipment_id = equipment_id.strip()
        self.result = result
        self.calibrated_on = calibrated_on or dt.date.today()
        self.valid_days = valid_days

    def valid_until(self) -> dt.date:
        return self.calibrated_on + dt.timedelta(days=self.valid_days)

    def is_valid(self, on: dt.date) -> bool:
        return self.result == "pass" and on <= self.valid_until()

    def is_due(self, on: dt.date) -> bool:
        return on > self.valid_until()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "record_id": self.record_id,
            "equipment_id": self.equipment_id,
            "result": self.result,
            "calibrated_on": self.calibrated_on.isoformat(),
            "valid_until": self.valid_until().isoformat(),
        }
