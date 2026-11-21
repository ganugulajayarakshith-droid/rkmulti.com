"""Tests for M51 Hardware — device_registry."""

from __future__ import annotations

import unittest

from modules.m51_hardware.device_registry import DeviceRegistry


class DeviceRegistryTests(unittest.TestCase):
    def test_register_and_update(self) -> None:
        registry = DeviceRegistry()
        registry.register("s1", "scale")
        registry.update_status("s1", "offline")
        self.assertEqual(registry.get("s1")["status"], "offline")
        self.assertEqual(len(registry), 1)

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeviceRegistry().register("s1", "teleporter")

    def test_unknown_raises(self) -> None:
        with self.assertRaises(KeyError):
            DeviceRegistry().get("missing")


if __name__ == "__main__":
    unittest.main()
