"""Tests for M57 Organization & Branch Engine — org_hierarchy."""

from __future__ import annotations

import unittest

from modules.m57_organization.org_hierarchy import OrgHierarchy
from modules.m57_organization.org_unit import OrgUnit


class OrgHierarchyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.hierarchy = OrgHierarchy()
        self.hierarchy.add(OrgUnit("HQ", "Head Office", unit_type="hq"))
        self.hierarchy.add(OrgUnit("R1", "Region North", unit_type="region", parent_id="HQ"))
        self.hierarchy.add(OrgUnit("B1", "Branch One", unit_type="branch", parent_id="R1"))

    def test_root_and_depth(self) -> None:
        self.assertEqual(self.hierarchy.root().org_unit_id, "HQ")
        self.assertEqual(self.hierarchy.depth("B1"), 2)

    def test_ancestors_and_descendants(self) -> None:
        self.assertEqual([u.org_unit_id for u in self.hierarchy.ancestors("B1")], ["R1", "HQ"])
        self.assertEqual([u.org_unit_id for u in self.hierarchy.descendants("HQ")], ["R1", "B1"])

    def test_is_ancestor(self) -> None:
        self.assertTrue(self.hierarchy.is_ancestor("HQ", "B1"))
        self.assertFalse(self.hierarchy.is_ancestor("B1", "HQ"))

    def test_duplicate_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.hierarchy.add(OrgUnit("HQ", "Duplicate", unit_type="hq"))

    def test_unknown_parent_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.hierarchy.add(OrgUnit("B2", "Orphan", parent_id="NOPE"))

    def test_remove_with_children_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.hierarchy.remove("R1")

    def test_remove_leaf(self) -> None:
        self.assertTrue(self.hierarchy.remove("B1"))
        self.assertIsNone(self.hierarchy.get("B1"))

    def test_by_type(self) -> None:
        branches = self.hierarchy.by_type("branch")
        self.assertEqual([b.org_unit_id for b in branches], ["B1"])


if __name__ == "__main__":
    unittest.main()
