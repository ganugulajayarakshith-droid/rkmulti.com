"""Tests for M01 Core Kernel — service_registry."""

from __future__ import annotations

import unittest

from core.service_registry import ServiceRegistry, ServiceRegistryError


class ServiceRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = ServiceRegistry()

    def test_register_and_get(self) -> None:
        service = object()
        self.registry.register("a", service, interface="IFoo")
        self.assertIs(self.registry.get("a"), service)
        self.assertIs(self.registry.get_required("a"), service)

    def test_get_required_unknown_raises(self) -> None:
        with self.assertRaises(ServiceRegistryError):
            self.registry.get_required("x")

    def test_unregister(self) -> None:
        self.registry.register("a", 1)
        self.assertTrue(self.registry.unregister("a"))
        self.assertFalse(self.registry.unregister("a"))

    def test_services_by_interface(self) -> None:
        self.registry.register("a", 1, interface="I")
        self.registry.register("b", 2, interface="I")
        self.registry.register("c", 3, interface="J")
        self.assertEqual(self.registry.services_by_interface("I"), ["a", "b"])

    def test_list_services_metadata(self) -> None:
        self.registry.register("a", 1, interface="I", metadata={"k": "v"})
        self.assertEqual(self.registry.list_services()["a"]["interface"], "I")
        self.assertEqual(self.registry.list_services()["a"]["metadata"], {"k": "v"})


if __name__ == "__main__":
    unittest.main()
