"""Tests for M52 Support — refund_request."""

from __future__ import annotations

import unittest

from modules.m52_support.refund_request import RefundRequest


class RefundRequestTests(unittest.TestCase):
    def test_approve_and_process(self) -> None:
        refund = RefundRequest("o1", "100", "damaged")
        refund.approve()
        refund.process()
        self.assertEqual(refund.status, "processed")

    def test_process_without_approval_raises(self) -> None:
        refund = RefundRequest("o1", "100", "damaged")
        with self.assertRaises(ValueError):
            refund.process()

    def test_zero_amount_raises(self) -> None:
        with self.assertRaises(ValueError):
            RefundRequest("o1", "0", "damaged")


if __name__ == "__main__":
    unittest.main()
