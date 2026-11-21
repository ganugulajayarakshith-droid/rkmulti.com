"""Tests for M33 AI Planner — plan_template."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m33_ai_planner.plan_template import PlanTemplate


class PlanTemplateTests(unittest.TestCase):
    def test_add_and_list_items(self) -> None:
        template = PlanTemplate("monthly", items=[
            {"item": "rice", "business_line": "kirana", "quantity": "5", "unit": "kg", "offset_days": 0},
            {"item": "water", "business_line": "ro_water", "quantity": "2", "unit": "can", "offset_days": 3},
        ])
        self.assertEqual(len(template), 2)
        self.assertEqual(template.items()[1]["offset_days"], 3)
        self.assertEqual(template.items()[0]["business_line"], "kirana")

    def test_remove_item(self) -> None:
        template = PlanTemplate("t", items=[{"item": "rice", "quantity": "5"}])
        removed = template.remove_item(0)
        self.assertEqual(removed["item"], "rice")
        self.assertEqual(len(template), 0)

    def test_invalid_item_raises(self) -> None:
        template = PlanTemplate("t")
        with self.assertRaises(ValueError):
            template.add_item({"item": "", "quantity": "1"})
        with self.assertRaises(ValueError):
            template.add_item({"item": "rice", "quantity": "0"})
        with self.assertRaises(ValueError):
            template.add_item({"item": "rice", "quantity": "abc"})

    def test_to_dict(self) -> None:
        template = PlanTemplate("t", items=[{"item": "rice", "quantity": "5"}])
        self.assertEqual(template.to_dict()["items"][0]["quantity"], "5")


if __name__ == "__main__":
    unittest.main()
