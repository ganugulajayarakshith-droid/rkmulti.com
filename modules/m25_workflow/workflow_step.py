"""M25 Business Workflow Engine — workflow_step.

Purpose
-------
A single workflow step.

Boundary
--------
* Reference data only.

Code → tests/modules/m25_workflow/test_workflow_step.py · 🔒 locked (M25).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WorkflowStep:
    step_id: str
    name: str

    def __post_init__(self) -> None:
        if not self.step_id.strip():
            raise ValueError("WFS-0001: step_id cannot be empty")
        if not self.name.strip():
            raise ValueError("WFS-0002: name cannot be empty")
