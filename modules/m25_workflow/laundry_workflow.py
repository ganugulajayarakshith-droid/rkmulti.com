"""M25 Business Workflow Engine — laundry_workflow.

Purpose
-------
Laundry workflow definition:
Pickup -> Received -> Weight -> Wash -> Dry -> Iron -> QC -> Ready -> Delivery -> Payment.

Boundary
--------
* Predefined workflow definition.

Code → tests/modules/m25_workflow/test_laundry_workflow.py · 🔒 locked (M25).
"""

from __future__ import annotations

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_step import WorkflowStep

_LAUNDRY_STEPS = [
    "Pickup", "Received", "Weight", "Wash", "Dry", "Iron", "QC", "Ready", "Delivery", "Payment",
]


def laundry_workflow() -> WorkflowDefinition:
    definition = WorkflowDefinition("laundry", "Laundry Workflow")
    for index, name in enumerate(_LAUNDRY_STEPS):
        definition.add_step(WorkflowStep(f"laundry_{index + 1}", name))
    return definition
