"""M24 Vehicle / Transport — driver.

Purpose
-------
A driver with licence and contact.

Boundary
--------
* Driver data.

Code → tests/modules/m24_vehicle/test_driver.py · 🔒 locked (M24).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class Driver:
    def __init__(self, driver_id: str, name: str, *, license_number: Optional[str] = None, phone: Optional[str] = None, status: str = "active") -> None:
        if not driver_id.strip():
            raise ValueError("DRV-0001: driver_id cannot be empty")
        if not name.strip():
            raise ValueError("DRV-0002: name cannot be empty")
        self.driver_id = driver_id.strip()
        self.name = name.strip()
        self.license_number = license_number
        self.phone = phone
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "driver_id": self.driver_id,
            "name": self.name,
            "license_number": self.license_number,
            "phone": self.phone,
            "status": self.status,
        }
