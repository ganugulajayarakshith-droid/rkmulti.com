"""M20 Delivery & Pickup — delivery_tracking.

Purpose
-------
Tracking events for a delivery (status + location).

Boundary
--------
* Tracking log. No business logic.

Code → tests/modules/m20_delivery/test_delivery_tracking.py · 🔒 locked (M20).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class TrackingEvent:
    delivery_id: str
    status: str
    location: str = ""
    timestamp: float = field(default_factory=time.time)
    event_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class DeliveryTracking:
    def __init__(self) -> None:
        self.events: List[TrackingEvent] = []

    def record(self, delivery_id: str, status: str, location: str = "") -> TrackingEvent:
        if not delivery_id.strip():
            raise ValueError("DT-0001: delivery_id cannot be empty")
        event = TrackingEvent(delivery_id.strip(), status, location)
        self.events.append(event)
        return event

    def history(self, delivery_id: str) -> List[TrackingEvent]:
        return [e for e in self.events if e.delivery_id == delivery_id]

    def latest(self, delivery_id: str) -> Optional[TrackingEvent]:
        history = self.history(delivery_id)
        return history[-1] if history else None

    def __len__(self) -> int:
        return len(self.events)
