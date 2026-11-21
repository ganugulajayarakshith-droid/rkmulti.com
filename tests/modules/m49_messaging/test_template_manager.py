"""Tests for M49 Messaging — template_manager."""

from __future__ import annotations

import unittest

from modules.m49_messaging.template_manager import TemplateManager


class TemplateManagerTests(unittest.TestCase):
    def test_render(self) -> None:
        manager = TemplateManager()
        manager.register("order", "Order {{ id }} confirmed")
        self.assertEqual(manager.render("order", {"id": "123"}), "Order 123 confirmed")

    def test_unknown_template_raises(self) -> None:
        with self.assertRaises(KeyError):
            TemplateManager().render("missing", {})

    def test_missing_key_raises(self) -> None:
        manager = TemplateManager()
        manager.register("order", "Order {{ id }}")
        with self.assertRaises(ValueError):
            manager.render("order", {})


if __name__ == "__main__":
    unittest.main()
