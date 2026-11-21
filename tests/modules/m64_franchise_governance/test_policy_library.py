"""Tests for M64 Franchise Governance — policy_library."""

from __future__ import annotations

import unittest

from modules.m64_franchise_governance.policy import Policy
from modules.m64_franchise_governance.policy_library import PolicyLibrary


class PolicyLibraryTests(unittest.TestCase):
    def test_publish_and_get(self) -> None:
        library = PolicyLibrary()
        policy = Policy("P1", "Brand Usage", category="brand", mandatory=True)
        library.publish(policy)
        self.assertEqual(library.get("P1"), policy)
        self.assertEqual(library.count(), 1)

    def test_duplicate_raises(self) -> None:
        library = PolicyLibrary()
        library.publish(Policy("P1", "Brand Usage"))
        with self.assertRaises(ValueError):
            library.publish(Policy("P1", "Duplicate"))

    def test_retire(self) -> None:
        library = PolicyLibrary()
        policy = Policy("P1", "Brand Usage")
        library.publish(policy)
        library.retire("P1")
        self.assertEqual(policy.status, "retired")

    def test_unknown_retire_raises(self) -> None:
        library = PolicyLibrary()
        with self.assertRaises(KeyError):
            library.retire("NOPE")

    def test_mandatory_policies(self) -> None:
        library = PolicyLibrary()
        library.publish(Policy("P1", "Brand", mandatory=True))
        library.publish(Policy("P2", "Ops", mandatory=False))
        self.assertEqual([p.policy_id for p in library.mandatory_policies()], ["P1"])

    def test_audit_trail(self) -> None:
        library = PolicyLibrary()
        library.publish(Policy("P1", "Brand"))
        self.assertGreater(len(library._audit), 0)


if __name__ == "__main__":
    unittest.main()
