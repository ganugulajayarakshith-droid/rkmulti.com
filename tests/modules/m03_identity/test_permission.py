"""Tests for M03 Identity & Access — permission."""

from __future__ import annotations

import unittest

from modules.m03_identity.permission import Permission


class PermissionTests(unittest.TestCase):
    def test_parses_resource_action(self) -> None:
        perm = Permission("order:create")
        self.assertEqual(perm.resource, "order")
        self.assertEqual(perm.action, "create")

    def test_normalizes_case(self) -> None:
        self.assertEqual(Permission("Order:Create").name, "order:create")

    def test_equality_with_string(self) -> None:
        self.assertEqual(Permission("order:create"), "order:create")
        self.assertEqual(Permission("order:create"), " ORDER:CREATE ")

    def test_hashable(self) -> None:
        self.assertEqual(len({Permission("a:b"), Permission("a:b")}), 1)

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Permission("  ")


if __name__ == "__main__":
    unittest.main()
