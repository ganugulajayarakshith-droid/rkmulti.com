"""M25 Business Workflow Engine — water_filling_workflow.

Purpose
-------
Water filling workflow definition:
Source -> Treatment -> Test -> Fill -> Seal -> Stock -> Delivery -> Can return.

Boundary
--------
* Predefined workflow definition.

Code → tests/modules/m25_workflow/test_water_filling_workflow.py · 🔒 locked (M25).
"""

from __future__ import annotations

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_step import WorkflowStep

_STEPS = ["Source", "Treatment", "Test", "Fill", "Seal", "Stock", "Delivery", "Can return"]


def water_filling_workflow() -> WorkflowDefinition:
    definition = WorkflowDefinition("water_filling", "Water Filling Workflow")
    for index, name in enumerate(_STEPS):
        definition.add_step(WorkflowStep(f"water_{index + 1}", name))
    return definition
