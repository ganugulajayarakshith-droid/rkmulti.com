"""M51 Hardware — scale_driver.

Purpose
-------
Digital weighing scale driver (simulated): reads weight, supports tare, and
computes net weight.

Boundary
--------
* Scale read/tare math only. Billable quantity lives in M10.

Code → tests/modules/m51_hardware/test_scale_driver.py · 🔒 locked (M51).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional


class ScaleDriver:
    """Simulated digital scale."""

    def __init__(self, device_id: str) -> None:
        if not device_id.strip():
            raise ValueError("SCD-0001: device_id cannot be empty")
        self.device_id = device_id.strip()
        self._tare = Decimal("0")
        self._last: Optional[Decimal] = None

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SCD-0002: invalid decimal {value!r}") from exc

    def read(self, weight: object) -> Decimal:
        weight_dec = self._dec(weight)
        if weight_dec < 0:
            raise ValueError("SCD-0003: weight cannot be negative")
        self._last = weight_dec
        return weight_dec

    def tare(self) -> None:
        if self._last is None:
            raise ValueError("SCD-0004: no reading to tare")
        self._tare = self._last

    def net(self, weight: object) -> Decimal:
        net = self._dec(weight) - self._tare
        if net < 0:
            raise ValueError("SCD-0005: net weight cannot be negative")
        return net

    @property
    def last_reading(self) -> Optional[Decimal]:
        return self._last

    def to_dict(self) -> Dict[str, Any]:
        return {
            "device_id": self.device_id,
            "tare": str(self._tare),
            "last_reading": str(self._last) if self._last is not None else None,
        }
