"""Tests for M29 Telephony Integration — voicemail."""

from __future__ import annotations

import unittest

from modules.m29_telephony.voicemail import VoicemailBox


class VoicemailBoxTests(unittest.TestCase):
    def test_record_and_mark_read(self) -> None:
        box = VoicemailBox()
        message = box.record("call1", "100", transcription="Please call back")
        self.assertEqual(len(box.unread()), 1)
        self.assertTrue(box.mark_read(message.voicemail_id))
        self.assertEqual(len(box.unread()), 0)
        self.assertFalse(box.mark_read("nope"))

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            VoicemailBox().record("", "100")


if __name__ == "__main__":
    unittest.main()
