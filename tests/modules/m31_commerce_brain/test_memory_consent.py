"""Tests for M31 Personal Commerce Brain — memory_consent."""

from __future__ import annotations

import unittest

from modules.m31_commerce_brain.memory_consent import MemoryConsent, MemoryConsentStore


class MemoryConsentTests(unittest.TestCase):
    def test_defaults_to_granted(self) -> None:
        consent = MemoryConsent("c1", "preferences")
        self.assertTrue(consent.is_granted())
        self.assertEqual(consent.scope, "preferences")

    def test_revoke_and_grant(self) -> None:
        consent = MemoryConsent("c1", "purchase_history")
        consent.revoke()
        self.assertFalse(consent.is_granted())
        consent.grant()
        self.assertTrue(consent.is_granted())
        self.assertIsNone(consent.revoked_at)

    def test_invalid_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            MemoryConsent("", "preferences")
        with self.assertRaises(ValueError):
            MemoryConsent("c1", "unknown_scope")
        with self.assertRaises(ValueError):
            MemoryConsent("c1", "preferences", status="bogus")

    def test_store_can_use_and_revoke_all(self) -> None:
        store = MemoryConsentStore()
        store.grant("c1", "preferences")
        store.grant("c1", "purchase_history")
        self.assertTrue(store.can_use("c1", "preferences"))
        self.assertFalse(store.can_use("c2", "preferences"))
        self.assertEqual(store.revoke_all("c1"), 2)
        self.assertFalse(store.can_use("c1", "preferences"))

    def test_store_upsert_type_error(self) -> None:
        store = MemoryConsentStore()
        with self.assertRaises(TypeError):
            store.upsert("not-a-consent")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
