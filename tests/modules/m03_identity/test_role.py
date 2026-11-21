"""Tests for M03 Identity & Access — role."""

from __future__ import annotations

import unittest

from modules.m03_identity.role import Role


class RoleTests(unittest.TestCase):
    def test_create_with_permissions(self) -> None:
        role = Role("cashier", permissions=["order:create", "bill:create"])
        self.assertEqual(role.permission_names(), {"order:create", "bill:create"})

    def test_add_remove_permission(self) -> None:
        role = Role("cashier")
        role.add_permission("order:create")
        self.assertTrue(role.has_permission("order:create"))
        self.assertTrue(role.remove_permission("order:create"))
        self.assertFalse(role.remove_permission("order:create"))

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Role("  ")

    def test_equality(self) -> None:
        self.assertEqual(Role("cashier"), Role("CASHIER"))


if __name__ == "__main__":
    unittest.main()
