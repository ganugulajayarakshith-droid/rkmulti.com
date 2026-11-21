"""M25 Business Workflow Engine — workflow_instance.

Purpose
-------
A running instance of a workflow definition with current step + status.

Boundary
--------
* Instance state.

Code → tests/modules/m25_workflow/test_workflow_instance.py · 🔒 locked (M25).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_step import WorkflowStep


class WorkflowInstance:
    def __init__(self, instance_id: Optional[str], definition: WorkflowDefinition, *, status: str = "created") -> None:
        self.instance_id = instance_id or uuid.uuid4().hex
        self.definition = definition
        self.current_index = 0
        self.status = status

    def current_step(self) -> Optional[WorkflowStep]:
        return self.definition.step_at(self.current_index)

    def advance(self) -> Optional[WorkflowStep]:
        if self.current_index < self.definition.step_count:
            self.current_index += 1
        if self.is_complete():
            self.status = "completed"
        return self.current_step()

    def is_complete(self) -> bool:
        return self.current_index >= self.definition.step_count

    def to_dict(self) -> Dict[str, Any]:
        current = self.current_step()
        return {
            "instance_id": self.instance_id,
            "definition_id": self.definition.definition_id,
            "status": self.status,
            "current_step": current.name if current else None,
        }
