"""Tests for M52 Support — return_request."""

from __future__ import annotations

import unittest

from modules.m52_support.return_request import ReturnRequest


class ReturnRequestTests(unittest.TestCase):
    def test_approve(self) -> None:
        request = ReturnRequest("o1", "i1", "wrong item")
        request.approve()
        self.assertEqual(request.status, "approved")

    def test_reject(self) -> None:
        request = ReturnRequest("o1", "i1", "wrong item")
        request.reject()
        self.assertEqual(request.status, "rejected")


if __name__ == "__main__":
    unittest.main()
