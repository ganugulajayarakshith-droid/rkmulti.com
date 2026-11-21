"""Tests for M01 Core Kernel — security."""

from __future__ import annotations

import unittest

from core.security import (
    constant_time_compare,
    generate_token,
    hash_token,
    is_strong_password,
    mask_secret,
    sign,
    verify_signature,
)


class SecurityTests(unittest.TestCase):
    def test_hash_token(self) -> None:
        self.assertEqual(hash_token("abc"), hash_token("abc"))
        self.assertNotEqual(hash_token("abc"), hash_token("abd"))

    def test_constant_time_compare(self) -> None:
        self.assertTrue(constant_time_compare("a", "a"))
        self.assertFalse(constant_time_compare("a", "b"))

    def test_generate_token(self) -> None:
        token1 = generate_token()
        token2 = generate_token()
        self.assertNotEqual(token1, token2)
        self.assertGreaterEqual(len(token1), 32)

    def test_mask_secret(self) -> None:
        self.assertEqual(mask_secret("1234567890", 4), "******7890")
        self.assertEqual(mask_secret("abc", 4), "***")

    def test_is_strong_password(self) -> None:
        self.assertTrue(is_strong_password("Abcd1234"))
        self.assertFalse(is_strong_password("abcd1234"))
        self.assertFalse(is_strong_password("Abcdefgh"))
        self.assertFalse(is_strong_password("Abcd1"))

    def test_sign_verify(self) -> None:
        signature = sign("payload", "key")
        self.assertTrue(verify_signature("payload", signature, "key"))
        self.assertFalse(verify_signature("payload2", signature, "key"))


if __name__ == "__main__":
    unittest.main()
