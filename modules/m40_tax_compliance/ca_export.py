"""M40 Tax — ca_export.

Purpose
-------
Exports accounting/tax records for a Chartered Accountant (or filing tool).

Boundary
--------
* Record collection + export formatting only.

Code → tests/modules/m40_tax_compliance/test_ca_export.py · 🔒 locked (M40).
"""

from __future__ import annotations

from typing import Any, Dict, List


class CaExport:
    """Collects records and exports them for the CA."""

    def __init__(self) -> None:
        self._records: List[Dict[str, Any]] = []

    def add_record(self, record: Dict[str, Any]) -> None:
        if not isinstance(record, dict):
            raise TypeError("CAX-0001: record must be a dict")
        self._records.append(record)

    def records(self) -> List[Dict[str, Any]]:
        return list(self._records)

    def export(self, format: str = "json") -> Dict[str, Any]:
        if format not in {"json", "csv"}:
            raise ValueError(f"CAX-0002: unsupported format {format!r}")
        return {"format": format, "count": len(self._records), "records": list(self._records)}

    def to_dict(self) -> Dict[str, Any]:
        return self.export()

    def __len__(self) -> int:
        return len(self._records)
