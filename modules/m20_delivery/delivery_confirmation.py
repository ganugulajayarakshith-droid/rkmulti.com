"""M20 Delivery & Pickup — delivery_confirmation.

Purpose
-------
Confirms a delivery with signature/photo/notes.

Boundary
--------
* Confirmation data.

Code → tests/modules/m20_delivery/test_delivery_confirmation.py · 🔒 locked (M20).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Optional

from modules.m20_delivery.delivery import Delivery


@dataclass
class ConfirmationRecord:
    delivery_id: str
    signature: Optional[str] = None
    photo_url: Optional[str] = None
    notes: str = ""
    timestamp: float = field(default_factory=time.time)
    confirmation_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class DeliveryConfirmation:
    def confirm(self, delivery: Delivery, *, signature: Optional[str] = None, photo_url: Optional[str] = None, notes: str = "") -> ConfirmationRecord:
        delivery.set_status("delivered")
        return ConfirmationRecord(delivery.delivery_id, signature, photo_url, notes)
