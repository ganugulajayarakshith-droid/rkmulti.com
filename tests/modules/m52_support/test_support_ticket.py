"""Tests for M52 Support — support_ticket."""

from __future__ import annotations

import unittest

from modules.m52_support.support_ticket import SupportTicket


class SupportTicketTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        ticket = SupportTicket("c1", "Order issue")
        ticket.assign("agent1")
        ticket.start()
        ticket.resolve()
        ticket.close()
        self.assertEqual(ticket.status, "closed")
        self.assertEqual(ticket.assigned_agent, "agent1")

    def test_invalid_priority_raises(self) -> None:
        with self.assertRaises(ValueError):
            SupportTicket("c1", "x", priority="urgent")


if __name__ == "__main__":
    unittest.main()
