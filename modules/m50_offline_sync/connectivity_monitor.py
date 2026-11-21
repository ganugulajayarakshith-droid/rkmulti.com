"""M50 Offline Sync — connectivity_monitor.

Purpose
-------
Tracks online/offline connectivity and records state transitions.

Boundary
--------
* Connectivity state only. No network I/O.

Code → tests/modules/m50_offline_sync/test_connectivity_monitor.py · 🔒 locked (M50).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, List


class ConnectivityMonitor:
    """Tracks online/offline state transitions."""

    def __init__(self, *, online: bool = True) -> None:
        self._online = online
        self._transitions: List[Dict[str, str]] = [{"state": self._state(), "at": dt.datetime.now(dt.timezone.utc).isoformat()}]

    def _state(self) -> str:
        return "online" if self._online else "offline"

    def is_online(self) -> bool:
        return self._online

    def set_online(self, online: bool) -> None:
        if online != self._online:
            self._online = online
            self._transitions.append({"state": self._state(), "at": dt.datetime.now(dt.timezone.utc).isoformat()})

    def transitions(self) -> List[Dict[str, str]]:
        return [dict(t) for t in self._transitions]

    def to_dict(self) -> Dict[str, Any]:
        return {"online": self._online, "transitions": self.transitions()}

    def __len__(self) -> int:
        return len(self._transitions)
