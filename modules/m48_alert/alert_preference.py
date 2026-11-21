"""M48 Alert — alert_preference.

Purpose
-------
Per-recipient channel preferences for alert delivery (enable/disable channels).

Boundary
--------
* Channel toggles only. No message dispatch (see M49).

Code → tests/modules/m48_alert/test_alert_preference.py · 🔒 locked (M48).
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

_CHANNELS = {"push", "whatsapp", "voice", "chat", "sms", "email"}


class AlertPreference:
    """Channel preferences for a recipient."""

    def __init__(self, recipient_id: str, enabled: Optional[Iterable[str]] = None) -> None:
        if not recipient_id.strip():
            raise ValueError("ALF-0001: recipient_id cannot be empty")
        self.recipient_id = recipient_id.strip()
        self._enabled: set[str] = set()
        for channel in enabled or ():
            self.enable(channel)

    def enable(self, channel: str) -> None:
        if channel not in _CHANNELS:
            raise ValueError(f"ALF-0002: invalid channel {channel!r}")
        self._enabled.add(channel)

    def disable(self, channel: str) -> None:
        if channel not in _CHANNELS:
            raise ValueError(f"ALF-0002: invalid channel {channel!r}")
        self._enabled.discard(channel)

    def is_enabled(self, channel: str) -> bool:
        return channel in self._enabled

    def channels(self) -> List[str]:
        return sorted(self._enabled)

    def to_dict(self) -> Dict[str, Any]:
        return {"recipient_id": self.recipient_id, "channels": self.channels()}

    def __len__(self) -> int:
        return len(self._enabled)
