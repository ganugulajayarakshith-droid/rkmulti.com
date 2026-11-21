"""M04 Customer Management — customer_history.

Purpose
-------
Ordered record of significant events for a customer (orders, support,
segment changes), bounded to a fixed size.

Boundary
--------
* In-memory event log. No business logic.

Code → tests/modules/m04_customer/test_customer_history.py · 🔒 locked (M04).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class CustomerEvent:
    event_type: str
    description: str
    timestamp: float = field(default_factory=time.time)
    event_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class CustomerHistory:
    def __init__(self, customer_id: str, max_events: int = 1000) -> None:
        if not customer_id.strip():
            raise ValueError("CH-0001: customer_id cannot be empty")
        if max_events < 0:
            raise ValueError("CH-0002: max_events must be >= 0")
        self.customer_id = customer_id.strip()
        self.max_events = max_events
        self.events: List[CustomerEvent] = []

    def record(self, event_type: str, description: str) -> CustomerEvent:
        if not event_type.strip():
            raise ValueError("CH-0003: event_type cannot be empty")
        event = CustomerEvent(event_type=event_type.strip(), description=description)
        self.events.append(event)
        if len(self.events) > self.max_events:
            self.events = self.events[-self.max_events :]
        return event

    def recent(self, limit: int = 20) -> List[CustomerEvent]:
        if limit < 0:
            raise ValueError("CH-0004: limit must be >= 0")
        return list(reversed(self.events[-limit:]))

    def events_by_type(self, event_type: str) -> List[CustomerEvent]:
        return [e for e in self.events if e.event_type == event_type]

    def __len__(self) -> int:
        return len(self.events)
