"""M29 Telephony Integration — call_session.

Purpose
-------
A live call session state machine (dialing -> ringing -> active -> ended).

Boundary
--------
* Session state only.

Code → tests/modules/m29_telephony/test_call_session.py · 🔒 locked (M29).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_VALID_STATES = {"dialing", "ringing", "active", "ended", "failed"}


class CallSession:
    def __init__(self, session_id: Optional[str], from_number: str, to_number: str, *, state: str = "dialing") -> None:
        if not from_number.strip():
            raise ValueError("CS-0001: from_number cannot be empty")
        if not to_number.strip():
            raise ValueError("CS-0002: to_number cannot be empty")
        if state not in _VALID_STATES:
            raise ValueError(f"CS-0003: invalid state {state!r}")
        self.session_id = session_id or uuid.uuid4().hex
        self.from_number = from_number.strip()
        self.to_number = to_number.strip()
        self.state = state

    def answer(self) -> None:
        if self.state not in ("dialing", "ringing"):
            raise ValueError("CS-0004: cannot answer in current state")
        self.state = "active"

    def end(self) -> None:
        if self.state == "ended":
            return
        self.state = "ended"

    def fail(self) -> None:
        self.state = "failed"

    def is_active(self) -> bool:
        return self.state == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "from_number": self.from_number,
            "to_number": self.to_number,
            "state": self.state,
        }
