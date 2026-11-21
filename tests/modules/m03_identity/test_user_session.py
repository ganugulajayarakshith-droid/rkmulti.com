"""Tests for M03 Identity & Access — user_session."""

from __future__ import annotations

import unittest

from modules.m03_identity.user_session import UserSession


class UserSessionTests(unittest.TestCase):
    def test_active_without_expiry(self) -> None:
        session = UserSession(None, "u1")
        self.assertTrue(session.is_active)
        self.assertFalse(session.is_expired())

    def test_expiry(self) -> None:
        session = UserSession(None, "u1", expires_at=1000)
        self.assertFalse(session.is_expired(now=999))
        self.assertTrue(session.is_expired(now=1000))

    def test_remaining_seconds(self) -> None:
        session = UserSession(None, "u1", expires_at=1000)
        self.assertEqual(session.remaining_seconds(now=980), 20.0)
        self.assertEqual(session.remaining_seconds(now=1200), 0.0)

    def test_revoke(self) -> None:
        session = UserSession(None, "u1")
        session.revoke()
        self.assertTrue(session.is_expired())

    def test_to_dict(self) -> None:
        data = UserSession("s1", "u1", expires_at=1000).to_dict()
        self.assertEqual(data["session_id"], "s1")
        self.assertEqual(data["expires_at"], 1000)


if __name__ == "__main__":
    unittest.main()
