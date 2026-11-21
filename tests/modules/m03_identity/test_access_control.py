"""Tests for M03 Identity & Access — access_control."""

from __future__ import annotations

import unittest

from modules.m03_identity.access_control import AccessControl
from modules.m03_identity.role import Role


class AccessControlTests(unittest.TestCase):
    def setUp(self) -> None:
        self.acl = AccessControl()
        self.acl.register_role(Role("cashier", permissions=["order:create", "bill:view"]))
        self.acl.register_role(Role("manager", permissions=["order:create", "price:change"]))
        self.acl.assign_role("u1", "cashier")
        self.acl.assign_role("u2", "manager")

    def test_permissions_for(self) -> None:
        self.assertEqual(self.acl.permissions_for("u1"), {"order:create", "bill:view"})

    def test_has_permission(self) -> None:
        self.assertTrue(self.acl.has_permission("u1", "order:create"))
        self.assertFalse(self.acl.has_permission("u1", "price:change"))

    def test_has_all_and_any(self) -> None:
        self.assertTrue(self.acl.has_all("u2", ["order:create", "price:change"]))
        self.assertFalse(self.acl.has_all("u1", ["order:create", "price:change"]))
        self.assertTrue(self.acl.has_any("u1", ["price:change", "bill:view"]))

    def test_assign_unknown_role_returns_false(self) -> None:
        self.assertFalse(self.acl.assign_role("u3", "nope"))

    def test_revoke_role(self) -> None:
        self.assertTrue(self.acl.revoke_role("u1", "cashier"))
        self.assertFalse(self.acl.has_permission("u1", "order:create"))

    def test_multiple_roles_union_permissions(self) -> None:
        self.acl.assign_role("u1", "manager")
        self.assertTrue(self.acl.has_permission("u1", "price:change"))
        self.assertTrue(self.acl.has_permission("u1", "bill:view"))


if __name__ == "__main__":
    unittest.main()
