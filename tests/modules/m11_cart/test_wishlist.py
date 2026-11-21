"""Tests for M11 Cart — wishlist."""

from __future__ import annotations

import unittest

from modules.m11_cart.wishlist import Wishlist


class WishlistTests(unittest.TestCase):
    def test_add_remove_contains(self) -> None:
        wishlist = Wishlist("c1")
        wishlist.add("p1")
        wishlist.add("p1")  # dedupe
        self.assertTrue(wishlist.contains("p1"))
        self.assertEqual(len(wishlist), 1)
        self.assertTrue(wishlist.remove("p1"))
        self.assertFalse(wishlist.remove("p1"))

    def test_invalid_customer_raises(self) -> None:
        with self.assertRaises(ValueError):
            Wishlist("  ")


if __name__ == "__main__":
    unittest.main()
