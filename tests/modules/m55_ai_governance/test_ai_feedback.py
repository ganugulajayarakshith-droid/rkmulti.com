"""Tests for M55 AI Governance — ai_feedback."""

from __future__ import annotations

import unittest

from modules.m55_ai_governance.ai_feedback import AiFeedback


class AiFeedbackTests(unittest.TestCase):
    def test_average(self) -> None:
        feedback = AiFeedback()
        feedback.submit(5)
        feedback.submit(3)
        self.assertEqual(feedback.average_rating(), 4.0)

    def test_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            AiFeedback().submit(6)


if __name__ == "__main__":
    unittest.main()
