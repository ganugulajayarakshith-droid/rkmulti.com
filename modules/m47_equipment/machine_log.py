"""M47 Equipment — machine_log.

Purpose
-------
Machine operating log: records running hours/energy and aggregates totals.

Boundary
--------
* Operating log + totals only. No billing (see M38).

Code → tests/modules/m47_equipment/test_machine_log.py · 🔒 locked (M47).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class MachineLog:
    """Operating log for a machine."""

    def __init__(self, equipment_id: str) -> None:
        if not equipment_id.strip():
            raise ValueError("MCL-0001: equipment_id cannot be empty")
        self.equipment_id = equipment_id.strip()
        self._entries: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"MCL-0002: invalid decimal {value!r}") from exc

    def record(self, hours: object, *, energy_kwh: object = "0", on: Optional[dt.date] = None) -> None:
        hours_dec = self._dec(hours)
        if hours_dec < 0:
            raise ValueError("MCL-0003: hours cannot be negative")
        self._entries.append(
            {
                "entry_id": uuid.uuid4().hex,
                "hours": str(hours_dec),
                "energy_kwh": str(self._dec(energy_kwh)),
                "on": (on or dt.date.today()).isoformat(),
            }
        )

    def total_hours(self) -> Decimal:
        return sum((self._dec(e["hours"]) for e in self._entries), Decimal("0"))

    def total_energy(self) -> Decimal:
        return sum((self._dec(e["energy_kwh"]) for e in self._entries), Decimal("0"))

    def entries(self) -> List[Dict[str, str]]:
        return [{"entry_id": e["entry_id"], "hours": e["hours"], "energy_kwh": e["energy_kwh"], "on": e["on"]} for e in self._entries]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "equipment_id": self.equipment_id,
            "total_hours": str(self.total_hours()),
            "total_energy": str(self.total_energy()),
            "entries": self.entries(),
        }

    def __len__(self) -> int:
        return len(self._entries)
