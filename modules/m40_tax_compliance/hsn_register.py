"""M40 Tax — hsn_register.

Purpose
-------
HSN/SAC code register mapping codes to descriptions and GST rates.

Boundary
--------
* HSN reference + lookup only.

Code → tests/modules/m40_tax_compliance/test_hsn_register.py · 🔒 locked (M40).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class HsnEntry:
    """One HSN/SAC code entry."""

    def __init__(self, hsn_code: str, description: str, gst_rate: object) -> None:
        if not hsn_code.strip():
            raise ValueError("HSN-0001: hsn_code cannot be empty")
        rate = self._dec(gst_rate)
        if not 0 <= rate <= 100:
            raise ValueError("HSN-0002: gst_rate must be between 0 and 100")
        self.hsn_code = hsn_code.strip()
        self.description = description.strip()
        self.gst_rate = rate

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"HSN-0003: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "hsn_code": self.hsn_code,
            "description": self.description,
            "gst_rate": str(self.gst_rate),
        }


class HsnRegister:
    """A registry of HSN/SAC codes."""

    def __init__(self, entries: Optional[List[HsnEntry]] = None) -> None:
        self._entries: Dict[str, HsnEntry] = {}
        for entry in entries or []:
            self.add(entry)

    def add(self, entry: HsnEntry) -> HsnEntry:
        if not isinstance(entry, HsnEntry):
            raise TypeError("HSN-0004: expected HsnEntry")
        self._entries[entry.hsn_code] = entry
        return entry

    def get(self, hsn_code: str) -> Optional[HsnEntry]:
        return self._entries.get(hsn_code)

    def rate(self, hsn_code: str) -> Decimal:
        entry = self.get(hsn_code)
        return entry.gst_rate if entry else Decimal("0")

    def to_dict(self) -> Dict[str, Any]:
        return {code: entry.to_dict() for code, entry in self._entries.items()}

    def __len__(self) -> int:
        return len(self._entries)
