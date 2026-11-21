"""M29 Telephony Integration — telephony_provider.

Purpose
-------
Telephony provider seam (mock) that dials, answers, and hangs up calls.

Boundary
--------
* Integration seam. No real PSTN/VoIP.

Code → tests/modules/m29_telephony/test_telephony_provider.py · 🔒 locked (M29).
"""

from __future__ import annotations

import uuid
from typing import Dict


class TelephonyProvider:
    def __init__(self, name: str = "mock_provider") -> None:
        self.name = name
        self._active_calls: Dict[str, str] = {}

    def dial(self, from_number: str, to_number: str) -> str:
        if not from_number.strip() or not to_number.strip():
            raise ValueError("TP-0001: numbers cannot be empty")
        call_id = uuid.uuid4().hex
        self._active_calls[call_id] = "dialing"
        return call_id

    def answer(self, call_id: str) -> bool:
        if call_id not in self._active_calls:
            return False
        self._active_calls[call_id] = "active"
        return True

    def hangup(self, call_id: str) -> bool:
        if call_id not in self._active_calls:
            return False
        self._active_calls[call_id] = "ended"
        return True

    def state_of(self, call_id: str) -> str:
        return self._active_calls.get(call_id, "unknown")

    def active_calls(self) -> int:
        return sum(1 for s in self._active_calls.values() if s in ("dialing", "active"))
