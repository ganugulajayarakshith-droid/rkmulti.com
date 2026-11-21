"""Tests for M01 Core Kernel — plugin_manager."""

from __future__ import annotations

import unittest

from core.plugin_manager import PluginManager


class PluginManagerTests(unittest.TestCase):
    def test_register_get(self) -> None:
        manager = PluginManager()
        obj = object()
        manager.register_plugin("p", obj)
        self.assertIs(manager.get("p"), obj)
        self.assertTrue(manager.is_enabled("p"))

    def test_enable_disable(self) -> None:
        manager = PluginManager()
        manager.register_plugin("p", 1)
        manager.disable("p")
        self.assertFalse(manager.is_enabled("p"))
        manager.enable("p")
        self.assertTrue(manager.is_enabled("p"))

    def test_unregister(self) -> None:
        manager = PluginManager()
        manager.register_plugin("p", 1)
        self.assertTrue(manager.unregister("p"))
        self.assertFalse(manager.unregister("p"))

    def test_enabled_plugins(self) -> None:
        manager = PluginManager()
        manager.register_plugin("a", 1)
        manager.register_plugin("b", 2, enabled=False)
        self.assertEqual(manager.enabled_plugins(), ["a"])

    def test_hooks(self) -> None:
        manager = PluginManager()
        out: list = []
        manager.register_hook("startup", lambda x: out.append(x))
        manager.register_hook("startup", lambda x: out.append(x * 2))
        manager.call_hook("startup", 3)
        self.assertEqual(out, [3, 6])


if __name__ == "__main__":
    unittest.main()
