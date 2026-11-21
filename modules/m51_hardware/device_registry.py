"""M51 Hardware — device_registry.

Purpose
-------
Registry of connected hardware devices with type and status.

Boundary
--------
* Device registry only. Health lives in device_health.

Code → tests/modules/m51_hardware/test_device_registry.py · 🔒 locked (M51).
"""

from __future__ import annotations

from typing import Any, Dict, List

_TYPES = {"scale", "printer", "scanner", "other"}
_STATUSES = {"online", "offline", "faulty"}


class DeviceRegistry:
    """Registry of hardware devices."""

    def __init__(self) -> None:
        self._devices: Dict[str, Dict[str, Any]] = {}

    def register(self, device_id: str, device_type: str, *, status: str = "online") -> Dict[str, Any]:
        if not device_id.strip():
            raise ValueError("DVR-0001: device_id cannot be empty")
        if device_type not in _TYPES:
            raise ValueError(f"DVR-0002: invalid device_type {device_type!r}")
        if status not in _STATUSES:
            raise ValueError(f"DVR-0003: invalid status {status!r}")
        record = {"device_id": device_id.strip(), "device_type": device_type, "status": status}
        self._devices[device_id.strip()] = record
        return dict(record)

    def get(self, device_id: str) -> Dict[str, Any]:
        if device_id not in self._devices:
            raise KeyError(f"DVR-0004: unknown device {device_id!r}")
        return dict(self._devices[device_id])

    def update_status(self, device_id: str, status: str) -> None:
        if status not in _STATUSES:
            raise ValueError(f"DVR-0003: invalid status {status!r}")
        self.get(device_id)  # ensure exists
        self._devices[device_id]["status"] = status

    def devices(self) -> List[Dict[str, Any]]:
        return [dict(record) for record in self._devices.values()]

    def to_dict(self) -> Dict[str, Any]:
        return {"devices": self.devices()}

    def __len__(self) -> int:
        return len(self._devices)
