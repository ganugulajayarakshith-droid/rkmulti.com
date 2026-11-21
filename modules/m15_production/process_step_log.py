"""M15 Production & Processing — process_step_log.

Purpose
-------
Logs process steps for a batch (Raw -> QC -> Process -> Dehydrate -> Pack).

Boundary
--------
* Process log. No business logic.

Code → tests/modules/m15_production/test_process_step_log.py · 🔒 locked (M15).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import List


@dataclass
class ProcessStep:
    step_name: str
    batch_id: str
    notes: str = ""
    timestamp: float = field(default_factory=time.time)
    step_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class ProcessStepLog:
    def __init__(self) -> None:
        self.steps: List[ProcessStep] = []

    def log(self, batch_id: str, step_name: str, notes: str = "") -> ProcessStep:
        if not batch_id.strip():
            raise ValueError("PSL-0001: batch_id cannot be empty")
        if not step_name.strip():
            raise ValueError("PSL-0002: step_name cannot be empty")
        step = ProcessStep(step_name.strip(), batch_id.strip(), notes)
        self.steps.append(step)
        return step

    def steps_for(self, batch_id: str) -> List[ProcessStep]:
        return [s for s in self.steps if s.batch_id == batch_id]

    def __len__(self) -> int:
        return len(self.steps)
