"""Tests for M31 Personal Commerce Brain — customer_memory."""

from __future__ import annotations

import unittest

from modules.m31_commerce_brain.customer_memory import CustomerMemory
from modules.m31_commerce_brain.memory_consent import MemoryConsentStore


class CustomerMemoryTests(unittest.TestCase):
    def test_set_get_and_remove_fact(self) -> None:
        memory = CustomerMemory("c1")
        memory.set_fact("household_size", 4)
        self.assertEqual(memory.get_fact("household_size"), 4)
        self.assertEqual(memory.get_fact("missing", "n/a"), "n/a")
        self.assertEqual(len(memory), 1)
        self.assertEqual(memory.remove_fact("household_size"), 4)
        self.assertEqual(len(memory), 0)

    def test_record_and_filter_observations(self) -> None:
        memory = CustomerMemory("c1")
        memory.record_observation("prefers", "rice", scope="purchase_history")
        memory.record_observation("allergy", "peanuts", scope="preferences")
        self.assertEqual(len(memory.observations()), 2)
        self.assertEqual(len(memory.observations("prefers")), 1)
        self.assertEqual(memory.observations("prefers")[0]["value"], "rice")

    def test_merge_same_customer(self) -> None:
        a = CustomerMemory("c1")
        b = CustomerMemory("c1")
        a.set_fact("a", 1)
        b.set_fact("b", 2)
        a.merge(b)
        self.assertEqual(a.facts(), {"a": 1, "b": 2})

    def test_merge_different_customer_raises(self) -> None:
        a = CustomerMemory("c1")
        b = CustomerMemory("c2")
        with self.assertRaises(ValueError):
            a.merge(b)

    def test_consent_gating(self) -> None:
        store = MemoryConsentStore()
        memory = CustomerMemory("c1", consent_store=store, require_consent=True)
        with self.assertRaises(PermissionError):
            memory.set_fact("household_size", 4)
        store.grant("c1", "preferences")
        memory.set_fact("household_size", 4)
        self.assertEqual(memory.get_fact("household_size"), 4)

    def test_invalid_customer_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerMemory("   ")


if __name__ == "__main__":
    unittest.main()
