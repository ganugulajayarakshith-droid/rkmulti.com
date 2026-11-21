"""Tests for M57 Organization & Branch Engine — org_access."""

from __future__ import annotations

import unittest

from modules.m03_identity.role import Role
from modules.m57_organization.org_access import OrgAccess


class OrgAccessTests(unittest.TestCase):
    def setUp(self) -> None:
        self.access = OrgAccess()
        self.access.register_role(Role("manager", permissions=["order:create", "stock:view"]))

    def test_scoped_permission(self) -> None:
        self.access.assign_role("u1", "manager", org_unit_id="B001")
        self.assertTrue(self.access.has_permission("u1", "order:create", org_unit_id="B001"))
        self.assertFalse(self.access.has_permission("u1", "order:create", org_unit_id="B002"))

    def test_permission_without_scope(self) -> None:
        self.access.assign_role("u1", "manager")
        self.assertTrue(self.access.has_permission("u1", "stock:view", org_unit_id="B002"))

    def test_unknown_permission(self) -> None:
        self.access.assign_role("u1", "manager", org_unit_id="B001")
        self.assertFalse(self.access.has_permission("u1", "order:delete", org_unit_id="B001"))

    def test_set_scope(self) -> None:
        self.access.assign_role("u1", "manager")
        self.access.set_scope("u1", "B003")
        self.assertEqual(self.access.scope_for("u1"), "B003")

    def test_invalid_scope_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.access.set_scope("u1", "  ")

    def test_has_all(self) -> None:
        self.access.assign_role("u1", "manager", org_unit_id="B001")
        self.assertTrue(self.access.has_all("u1", ["order:create", "stock:view"], org_unit_id="B001"))
        self.assertFalse(self.access.has_all("u1", ["order:create", "order:delete"], org_unit_id="B001"))


if __name__ == "__main__":
    unittest.main()
