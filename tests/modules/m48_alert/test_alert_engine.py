"""Tests for M48 Alert — alert_engine."""

from __future__ import annotations

import unittest

from modules.m48_alert.alert_engine import AlertEngine
from modules.m48_alert.alert_rule import AlertRule


class AlertEngineTests(unittest.TestCase):
    def test_evaluate_sorted_by_priority(self) -> None:
        engine = AlertEngine(
            [
                AlertRule("low", "stock", "lt", "10", priority="low"),
                AlertRule("critical", "stock", "lt", "5", priority="critical"),
            ]
        )
        result = engine.evaluate({"stock": "2"})
        self.assertEqual([r["name"] for r in result], ["critical", "low"])

    def test_no_match(self) -> None:
        engine = AlertEngine([AlertRule("low", "stock", "lt", "10")])
        self.assertEqual(engine.evaluate({"stock": "100"}), [])

    def test_wrong_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            AlertEngine().add_rule("not-a-rule")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
