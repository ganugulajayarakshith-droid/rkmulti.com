"""M25 Business Workflow Engine — workflow_engine.

Purpose
-------
Registers definitions and drives instances through their steps.

Boundary
--------
* Workflow orchestration.

Code → tests/modules/m25_workflow/test_workflow_engine.py · 🔒 locked (M25).
"""

from __future__ import annotations

from typing import Dict, Optional

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_instance import WorkflowInstance


class WorkflowEngine:
    def __init__(self) -> None:
        self._definitions: Dict[str, WorkflowDefinition] = {}

    def register_definition(self, definition: WorkflowDefinition) -> None:
        self._definitions[definition.definition_id] = definition

    def start(self, definition_id: str, instance_id: Optional[str] = None) -> WorkflowInstance:
        definition = self._definitions.get(definition_id)
        if definition is None:
            raise ValueError(f"WFE-0001: unknown definition {definition_id!r}")
        return WorkflowInstance(instance_id, definition, status="running")

    def advance(self, instance: WorkflowInstance):
        return instance.advance()

    def is_complete(self, instance: WorkflowInstance) -> bool:
        return instance.is_complete()
