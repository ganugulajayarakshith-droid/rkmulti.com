"""M55 AI Governance — ai_evaluation.

Purpose
-------
Evaluates model predictions against ground truth to compute accuracy.

Boundary
--------
* Evaluation math only. No model retraining.

Code → tests/modules/m55_ai_governance/test_ai_evaluation.py · 🔒 locked (M55).
"""

from __future__ import annotations

from typing import Any, Dict


class AiEvaluation:
    """Tracks prediction correctness and accuracy."""

    def __init__(self) -> None:
        self._correct = 0
        self._total = 0

    def record(self, correct: bool) -> None:
        if not isinstance(correct, bool):
            raise TypeError("AEV-0001: correct must be a bool")
        self._total += 1
        if correct:
            self._correct += 1

    def accuracy(self) -> float:
        if self._total == 0:
            return 0.0
        return self._correct / self._total

    def to_dict(self) -> Dict[str, Any]:
        return {"correct": self._correct, "total": self._total, "accuracy": self.accuracy()}

    def __len__(self) -> int:
        return self._total
