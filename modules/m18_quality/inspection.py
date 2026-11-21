"""M18 Quality & Food Safety — inspection.

Purpose
-------
An inspection record with pass/fail result.

Boundary
--------
* Inspection data.

Code → tests/modules/m18_quality/test_inspection.py · 🔒 locked (M18).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]

_VALID_RESULTS = {"pass", "fail"}


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class Inspection:
    def __init__(self, inspection_id: str, subject: str, *, date: Optional[DateLike] = None, result: str = "pass", inspector: Optional[str] = None) -> None:
        if not inspection_id.strip():
            raise ValueError("INSP-0001: inspection_id cannot be empty")
        if result not in _VALID_RESULTS:
            raise ValueError(f"INSP-0002: invalid result {result!r}")
        self.inspection_id = inspection_id.strip()
        self.subject = subject
        self.date = _coerce_date(date)
        self.result = result
        self.inspector = inspector

    @property
    def passed(self) -> bool:
        return self.result == "pass"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "inspection_id": self.inspection_id,
            "subject": self.subject,
            "date": self.date.isoformat() if self.date else None,
            "result": self.result,
            "inspector": self.inspector,
        }
