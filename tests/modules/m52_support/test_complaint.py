"""Tests for M52 Support — complaint."""

from __future__ import annotations

import unittest

from modules.m52_support.complaint import Complaint


class ComplaintTests(unittest.TestCase):
    def test_resolve(self) -> None:
        complaint = Complaint("c1", "quality", "bad tomato")
        complaint.investigate()
        complaint.resolve()
        self.assertEqual(complaint.status, "resolved")

    def test_empty_description_raises(self) -> None:
        with self.assertRaises(ValueError):
            Complaint("c1", "quality", " ")


if __name__ == "__main__":
    unittest.main()
