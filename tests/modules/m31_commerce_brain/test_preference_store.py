"""Tests for M31 Personal Commerce Brain — preference_store."""

from __future__ import annotations

import unittest

from modules.m31_commerce_brain.memory_consent import MemoryConsentStore
from modules.m31_commerce_brain.preference_store import PreferenceStore


class PreferenceStoreTests(unittest.TestCase):
    def test_set_get_and_remove(self) -> None:
        store = PreferenceStore()
        store.set("c1", "language", "te")
        store.set("c1", "brand", "own")
        self.assertEqual(store.get("c1", "language"), "te")
        self.assertEqual(store.all("c1"), {"language": "te", "brand": "own"})
        self.assertTrue(store.has("c1", "brand"))
        self.assertEqual(store.remove("c1", "brand"), "own")
        self.assertFalse(store.has("c1", "brand"))

    def test_customers(self) -> None:
        store = PreferenceStore()
        store.set("c1", "language", "te")
        store.set("c2", "language", "en")
        self.assertEqual(store.customers(), ["c1", "c2"])
        self.assertEqual(len(store), 2)

    def test_invalid_input_raises(self) -> None:
        store = PreferenceStore()
        with self.assertRaises(ValueError):
            store.set("", "language", "te")
        with self.assertRaises(ValueError):
            store.set("c1", "   ", "te")

    def test_consent_gating(self) -> None:
        consent = MemoryConsentStore()
        store = PreferenceStore(consent_store=consent, require_consent=True)
        with self.assertRaises(PermissionError):
            store.set("c1", "language", "te")
        consent.grant("c1", "preferences")
        store.set("c1", "language", "te")
        self.assertEqual(store.get("c1", "language"), "te")


if __name__ == "__main__":
    unittest.main()
