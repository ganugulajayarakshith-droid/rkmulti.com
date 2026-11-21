"""Tests for M48 Alert — alert_template."""

from __future__ import annotations

import unittest

from modules.m48_alert.alert_template import AlertTemplate


class AlertTemplateTests(unittest.TestCase):
    def test_render(self) -> None:
        template = AlertTemplate("greet", "Hello {{ name }}")
        self.assertEqual(template.render({"name": "Ravi"}), "Hello Ravi")

    def test_missing_key_raises(self) -> None:
        with self.assertRaises(ValueError):
            AlertTemplate("greet", "Hello {{ name }}").render({})

    def test_empty_body_raises(self) -> None:
        with self.assertRaises(ValueError):
            AlertTemplate("greet", " ")


if __name__ == "__main__":
    unittest.main()
