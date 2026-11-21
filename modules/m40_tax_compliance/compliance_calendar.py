"""M40 Tax — compliance_calendar.

Purpose
-------
A compliance calendar of filing due dates with upcoming/overdue tracking.

Boundary
--------
* Calendar + due-date tracking only.

Code → tests/modules/m40_tax_compliance/test_compliance_calendar.py · 🔒 locked (M40).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional

_STATUSES = {"upcoming", "done"}


class ComplianceEvent:
    """One compliance deadline."""

    def __init__(
        self,
        name: str,
        due_on: dt.date,
        *,
        status: str = "upcoming",
        event_id: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("CCL-0001: name cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"CCL-0002: invalid status {status!r}")
        self.event_id = event_id or uuid.uuid4().hex
        self.name = name.strip()
        self.due_on = due_on
        self.status = status

    def mark_done(self) -> None:
        self.status = "done"

    def is_done(self) -> bool:
        return self.status == "done"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "event_id": self.event_id,
            "name": self.name,
            "due_on": self.due_on.isoformat(),
            "status": self.status,
        }


class ComplianceCalendar:
    """Tracks compliance events."""

    def __init__(self) -> None:
        self._events: List[ComplianceEvent] = []

    def add(self, name: str, due_on: dt.date) -> ComplianceEvent:
        event = ComplianceEvent(name, due_on)
        self._events.append(event)
        return event

    def events(self) -> List[ComplianceEvent]:
        return list(self._events)

    def upcoming(self, on: Optional[dt.date] = None) -> List[ComplianceEvent]:
        today = on or dt.date.today()
        return [e for e in self._events if not e.is_done() and e.due_on >= today]

    def overdue(self, on: Optional[dt.date] = None) -> List[ComplianceEvent]:
        today = on or dt.date.today()
        return [e for e in self._events if not e.is_done() and e.due_on < today]

    def mark_done(self, name: str) -> None:
        for event in self._events:
            if event.name == name:
                event.mark_done()
                return
        raise ValueError("CCL-0003: unknown event")

    def to_dict(self) -> Dict[str, Any]:
        return {"events": [e.to_dict() for e in self._events]}

    def __len__(self) -> int:
        return len(self._events)
