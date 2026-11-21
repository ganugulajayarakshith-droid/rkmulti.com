"""Tests for M57 Organization & Branch Engine — branch_network."""

from __future__ import annotations

import unittest

from modules.m02_business.branch import Branch
from modules.m57_organization.branch_network import BranchNetwork


class BranchNetworkTests(unittest.TestCase):
    def test_register_and_lookup(self) -> None:
        network = BranchNetwork()
        branch = Branch("B001", "Main", business_lines=["veg"])
        network.register(branch)
        self.assertEqual(network.get("B001"), branch)
        self.assertIn("B001", network)

    def test_duplicate_raises(self) -> None:
        network = BranchNetwork()
        network.register(Branch("B001", "Main"))
        with self.assertRaises(ValueError):
            network.register(Branch("B001", "Duplicate"))

    def test_active_and_inactive(self) -> None:
        network = BranchNetwork()
        network.register(Branch("B001", "Main"))
        network.register(Branch("B002", "Old", is_active=False))
        self.assertEqual(network.active_count, 1)
        self.assertEqual(network.inactive_branches()[0].branch_code, "B002")

    def test_branches_for_line(self) -> None:
        network = BranchNetwork()
        network.register(Branch("B001", "Main", business_lines=["veg", "kirana"]))
        network.register(Branch("B002", "West", business_lines=["fruits"]))
        self.assertEqual([b.branch_code for b in network.branches_for_line("veg")], ["B001"])

    def test_coverage(self) -> None:
        network = BranchNetwork()
        network.register(Branch("B001", "Main", business_lines=["veg"]))
        network.register(Branch("B002", "West", business_lines=["veg"]))
        self.assertEqual(network.business_line_coverage()["veg"], ["B001", "B002"])

    def test_unregister(self) -> None:
        network = BranchNetwork()
        network.register(Branch("B001", "Main"))
        self.assertTrue(network.unregister("B001"))
        self.assertFalse(network.unregister("B001"))


if __name__ == "__main__":
    unittest.main()
