"""M51 Hardware — device_health.

Purpose
-------
Device health: online status and heartbeat freshness within a threshold.

Boundary
--------
* Health signal only. Registry lives in device_registry.

Code → tests/modules/m51_hardware/test_device_health.py · 🔒 locked (M51).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, Optional


class DeviceHealth:
    """Tracks a device's online status and heartbeat."""

    def __init__(self, device_id: str, *, online: bool = True, timeout_seconds: int = 30) -> None:
        if not device_id.strip():
            raise ValueError("DVH-0001: device_id cannot be empty")
        if timeout_seconds <= 0:
            raise ValueError("DVH-0002: timeout_seconds must be positive")
        self.device_id = device_id.strip()
        self._online = online
        self.timeout_seconds = timeout_seconds
        self._last_heartbeat: Optional[dt.datetime] = dt.datetime.now(dt.timezone.utc) if online else None

    def heartbeat(self) -> None:
        self._last_heartbeat = dt.datetime.now(dt.timezone.utc)

    def set_online(self, online: bool) -> None:
        self._online = online
        if online:
            self._last_heartbeat = dt.datetime.now(dt.timezone.utc)
        else:
            self._last_heartbeat = None

    def is_healthy(self, now: Optional[dt.datetime] = None) -> bool:
        if not self._online or self._last_heartbeat is None:
            return False
        reference = now or dt.datetime.now(dt.timezone.utc)
        return (reference - self._last_heartbeat).total_seconds() <= self.timeout_seconds

    def to_dict(self) -> Dict[str, Any]:
        return {
            "device_id": self.device_id,
            "online": self._online,
            "timeout_seconds": self.timeout_seconds,
            "last_heartbeat": self._last_heartbeat.isoformat() if self._last_heartbeat else None,
        }
