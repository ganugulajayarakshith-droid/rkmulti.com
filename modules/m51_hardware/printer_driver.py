"""M51 Hardware — printer_driver.

Purpose
-------
Receipt/label printer driver (simulated): creates print jobs.

Boundary
--------
* Print job record only. Receipt content lives in M13.

Code → tests/modules/m51_hardware/test_printer_driver.py · 🔒 locked (M51).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, List


class PrinterDriver:
    """Simulated receipt printer."""

    def __init__(self, device_id: str) -> None:
        if not device_id.strip():
            raise ValueError("PRD-0001: device_id cannot be empty")
        self.device_id = device_id.strip()
        self._jobs: List[Dict[str, str]] = []

    def print_receipt(self, content: str) -> Dict[str, str]:
        if not content.strip():
            raise ValueError("PRD-0002: content cannot be empty")
        job = {
            "job_id": uuid.uuid4().hex,
            "device_id": self.device_id,
            "content": content,
            "status": "printed",
        }
        self._jobs.append(job)
        return dict(job)

    def jobs(self) -> List[Dict[str, str]]:
        return [dict(job) for job in self._jobs]

    def to_dict(self) -> Dict[str, Any]:
        return {"device_id": self.device_id, "jobs": self.jobs()}

    def __len__(self) -> int:
        return len(self._jobs)
