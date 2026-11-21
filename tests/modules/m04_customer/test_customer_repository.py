"""Tests for M04 Customer Management — customer_repository."""

from __future__ import annotations

import unittest

from modules.m04_customer.customer import Customer
from modules.m04_customer.customer_repository import CustomerRepository


class CustomerRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = CustomerRepository()
        self.repo.add(Customer("c1", "Ravi", phone="111", segment="household"))
        self.repo.add(Customer("c2", "Kiran", phone="222", segment="hotel"))
        self.repo.add(Customer("c3", "Ravi Kumar", phone="333", segment="hotel"))

    def test_add_and_get(self) -> None:
        self.assertEqual(self.repo.get("c1").name, "Ravi")

    def test_remove(self) -> None:
        self.assertTrue(self.repo.remove("c1"))
        self.assertFalse(self.repo.remove("c1"))

    def test_find_by_phone(self) -> None:
        self.assertEqual(self.repo.find_by_phone("222").customer_id, "c2")
        self.assertIsNone(self.repo.find_by_phone("999"))

    def test_find_by_segment(self) -> None:
        hotels = self.repo.find_by_segment("hotel")
        self.assertEqual(len(hotels), 2)

    def test_find_by_name(self) -> None:
        results = self.repo.find_by_name("ravi")
        self.assertEqual(len(results), 2)

    def test_len(self) -> None:
        self.assertEqual(len(self.repo), 3)


if __name__ == "__main__":
    unittest.main()
