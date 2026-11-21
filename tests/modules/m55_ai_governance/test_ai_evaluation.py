"""Tests for M55 AI Governance — ai_evaluation."""

from __future__ import annotations

import unittest

from modules.m55_ai_governance.ai_evaluation import AiEvaluation


class AiEvaluationTests(unittest.TestCase):
    def test_accuracy(self) -> None:
        evaluation = AiEvaluation()
        evaluation.record(True)
        evaluation.record(False)
        evaluation.record(True)
        self.assertEqual(evaluation.accuracy(), 2 / 3)

    def test_empty_returns_zero(self) -> None:
        self.assertEqual(AiEvaluation().accuracy(), 0.0)

    def test_non_bool_raises(self) -> None:
        with self.assertRaises(TypeError):
            AiEvaluation().record("yes")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
