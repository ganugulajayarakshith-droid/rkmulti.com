"""Tests for M03 Identity & Access — user."""

from __future__ import annotations

import unittest

from modules.m03_identity.user import User


class UserTests(unittest.TestCase):
    def test_create_with_roles(self) -> None:
        user = User("u1", "alice", roles=["cashier", "manager"])
        self.assertTrue(user.has_role("cashier"))
        self.assertEqual(sorted(user.roles), ["cashier", "manager"])

    def test_add_remove_role(self) -> None:
        user = User("u1", "alice")
        user.add_role("cashier")
        self.assertTrue(user.remove_role("cashier"))
        self.assertFalse(user.remove_role("cashier"))

    def test_is_active(self) -> None:
        self.assertTrue(User("u1", "alice").is_active)
        self.assertFalse(User("u1", "alice", status="locked").is_active)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            User("", "alice")
        with self.assertRaises(ValueError):
            User("u1", "  ")
        with self.assertRaises(ValueError):
            User("u1", "alice", status="nope")

    def test_to_dict(self) -> None:
        data = User("u1", "alice", roles=["cashier"]).to_dict()
        self.assertEqual(data["username"], "alice")
        self.assertEqual(data["roles"], ["cashier"])


if __name__ == "__main__":
    unittest.main()
