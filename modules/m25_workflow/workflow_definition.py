"""M25 Business Workflow Engine — workflow_definition.

Purpose
-------
An ordered sequence of workflow steps.

Boundary
--------
* Definition data.

Code → tests/modules/m25_workflow/test_workflow_definition.py · 🔒 locked (M25).
"""

from __future__ import annotations

from typing import List, Optional

from modules.m25_workflow.workflow_step import WorkflowStep


class WorkflowDefinition:
    def __init__(self, definition_id: str, name: str, *, steps: Optional[List[WorkflowStep]] = None) -> None:
        if not definition_id.strip():
            raise ValueError("WFD-0001: definition_id cannot be empty")
        if not name.strip():
            raise ValueError("WFD-0002: name cannot be empty")
        self.definition_id = definition_id.strip()
        self.name = name.strip()
        self._steps: List[WorkflowStep] = []
        for step in steps or []:
            self.add_step(step)

    def add_step(self, step: WorkflowStep) -> None:
        self._steps.append(step)

    def steps(self) -> List[WorkflowStep]:
        return list(self._steps)

    @property
    def step_count(self) -> int:
        return len(self._steps)

    def step_at(self, index: int) -> Optional[WorkflowStep]:
        if 0 <= index < len(self._steps):
            return self._steps[index]
        return None
