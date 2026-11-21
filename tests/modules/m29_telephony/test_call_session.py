"""Tests for M29 Telephony Integration — call_session."""

from __future__ import annotations

import unittest

from modules.m29_telephony.call_session import CallSession


class CallSessionTests(unittest.TestCase):
    def test_answer_and_end(self) -> None:
        session = CallSession(None, "100", "200")
        session.answer()
        self.assertTrue(session.is_active())
        session.end()
        self.assertEqual(session.state, "ended")

    def test_answer_when_ended_raises(self) -> None:
        session = CallSession(None, "100", "200")
        session.end()
        with self.assertRaises(ValueError):
            session.answer()

    def test_invalid_state_raises(self) -> None:
        with self.assertRaises(ValueError):
            CallSession(None, "100", "200", state="nope")


if __name__ == "__main__":
    unittest.main()
