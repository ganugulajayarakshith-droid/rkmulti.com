"""Tests for M01 Core Kernel — dependency_container."""

from __future__ import annotations

import unittest

from core.dependency_container import DependencyContainer, DependencyError


class DependencyContainerTests(unittest.TestCase):
    def test_singleton_resolves_same_instance(self) -> None:
        container = DependencyContainer()
        container.register("svc", lambda: object(), singleton=True)
        self.assertIs(container.resolve("svc"), container.resolve("svc"))

    def test_transient_resolves_new_instance(self) -> None:
        container = DependencyContainer()
        container.register("svc", lambda: object(), singleton=False)
        self.assertIsNot(container.resolve("svc"), container.resolve("svc"))

    def test_register_instance(self) -> None:
        container = DependencyContainer()
        obj = object()
        container.register_instance("x", obj)
        self.assertIs(container.resolve("x"), obj)

    def test_unknown_raises(self) -> None:
        container = DependencyContainer()
        with self.assertRaises(DependencyError):
            container.resolve("nope")

    def test_has_and_clear(self) -> None:
        container = DependencyContainer()
        container.register("a", lambda: 1)
        self.assertTrue(container.has("a"))
        container.clear()
        self.assertFalse(container.has("a"))


if __name__ == "__main__":
    unittest.main()
