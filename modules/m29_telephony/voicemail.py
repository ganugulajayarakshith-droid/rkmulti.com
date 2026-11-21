"""M29 Telephony Integration — voicemail.

Purpose
-------
Voicemail records with read/unread status.

Boundary
--------
* Voicemail data only.

Code → tests/modules/m29_telephony/test_voicemail.py · 🔒 locked (M29).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import List, Optional

_VALID_STATUS = {"new", "read"}


@dataclass
class Voicemail:
    voicemail_id: str
    call_id: str
    from_number: str
    transcription: str = ""
    status: str = "new"
    recorded_at: float = field(default_factory=time.time)


class VoicemailBox:
    def __init__(self) -> None:
        self.messages: List[Voicemail] = []

    def record(self, call_id: str, from_number: str, *, transcription: str = "") -> Voicemail:
        if not call_id.strip() or not from_number.strip():
            raise ValueError("VM-0001: call_id and from_number cannot be empty")
        message = Voicemail(uuid.uuid4().hex, call_id.strip(), from_number.strip(), transcription)
        self.messages.append(message)
        return message

    def unread(self) -> List[Voicemail]:
        return [m for m in self.messages if m.status == "new"]

    def mark_read(self, voicemail_id: str) -> bool:
        for message in self.messages:
            if message.voicemail_id == voicemail_id:
                message.status = "read"
                return True
        return False

    def __len__(self) -> int:
        return len(self.messages)
