"""M29 Telephony Integration — call_record.

Purpose
-------
A call record (inbound/outbound) with duration and status, held in a
call log for lookup and reporting.

Boundary
--------
* Call data only. No call-control logic.

Code → tests/modules/m29_telephony/test_call_record.py · 🔒 locked (M29).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List, Optional

_VALID_STATUS = {"completed", "missed", "failed", "busy"}
_VALID_DIRECTIONS = {"inbound", "outbound"}


@dataclass
class CallRecord:
    call_id: str
    direction: str
    from_number: str
    to_number: str
    duration_seconds: Optional[Decimal] = None
    status: str = "completed"
    started_at: float = field(default_factory=time.time)


class CallLog:
    def __init__(self) -> None:
        self.calls: List[CallRecord] = []

    def record(
        self,
        direction: str,
        from_number: str,
        to_number: str,
        *,
        duration_seconds: object = None,
        status: str = "completed",
    ) -> CallRecord:
        if direction not in _VALID_DIRECTIONS:
            raise ValueError("CR-0001: invalid direction")
        if status not in _VALID_STATUS:
            raise ValueError("CR-0002: invalid status")
        call = CallRecord(
            call_id=uuid.uuid4().hex,
            direction=direction,
            from_number=from_number,
            to_number=to_number,
            duration_seconds=Decimal(str(duration_seconds)) if duration_seconds is not None else None,
            status=status,
        )
        self.calls.append(call)
        return call

    def calls_for(self, number: str) -> List[CallRecord]:
        return [c for c in self.calls if c.from_number == number or c.to_number == number]

    def latest(self, number: str) -> Optional[CallRecord]:
        calls = self.calls_for(number)
        return calls[-1] if calls else None

    def __len__(self) -> int:
        return len(self.calls)
