"""M25 Business Workflow Engine — dehydration_workflow.

Purpose
-------
Dehydration workflow definition:
Raw -> QC -> Process -> Dehydrate -> Weight loss -> Pack -> Finished stock.

Boundary
--------
* Predefined workflow definition.

Code → tests/modules/m25_workflow/test_dehydration_workflow.py · 🔒 locked (M25).
"""

from __future__ import annotations

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_step import WorkflowStep

_STEPS = ["Raw", "QC", "Process", "Dehydrate", "Weight loss", "Pack", "Finished stock"]


def dehydration_workflow() -> WorkflowDefinition:
    definition = WorkflowDefinition("dehydration", "Dehydration Workflow")
    for index, name in enumerate(_STEPS):
        definition.add_step(WorkflowStep(f"dehyd_{index + 1}", name))
    return definition
