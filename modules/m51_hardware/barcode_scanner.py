"""M51 Hardware — barcode_scanner.

Purpose
-------
Barcode scanner driver (simulated): scans and normalizes barcodes.

Boundary
--------
* Scan normalization only. SKU mapping lives in M05.

Code → tests/modules/m51_hardware/test_barcode_scanner.py · 🔒 locked (M51).
"""

from __future__ import annotations

from typing import Any, Dict, List


class BarcodeScanner:
    """Simulated barcode scanner."""

    def __init__(self, device_id: str) -> None:
        if not device_id.strip():
            raise ValueError("BSC-0001: device_id cannot be empty")
        self.device_id = device_id.strip()
        self._scans: List[str] = []

    def scan(self, code: str) -> Dict[str, Any]:
        if not code.strip():
            raise ValueError("BSC-0002: barcode cannot be empty")
        normalized = code.strip().upper()
        self._scans.append(normalized)
        return {"code": normalized, "valid": normalized.isalnum(), "device_id": self.device_id}

    def scans(self) -> List[str]:
        return list(self._scans)

    def to_dict(self) -> Dict[str, Any]:
        return {"device_id": self.device_id, "scans": self.scans()}

    def __len__(self) -> int:
        return len(self._scans)
