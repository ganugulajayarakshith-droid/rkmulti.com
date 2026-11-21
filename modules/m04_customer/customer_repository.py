"""M04 Customer Management — customer_repository.

Purpose
-------
In-memory repository for customers with common lookups (by id, phone,
segment, name substring).

Boundary
--------
* Storage/lookup only. No business logic.

Code → tests/modules/m04_customer/test_customer_repository.py · 🔒 locked (M04).
"""

from __future__ import annotations

from typing import List, Optional

from modules.m04_customer.customer import Customer
from modules.m04_customer.customer_segment import CustomerSegment


class CustomerRepository:
    def __init__(self) -> None:
        self._customers = {}

    def add(self, customer: Customer) -> Customer:
        self._customers[customer.customer_id] = customer
        return customer

    def get(self, customer_id: str) -> Optional[Customer]:
        return self._customers.get(customer_id)

    def remove(self, customer_id: str) -> bool:
        return self._customers.pop(customer_id, None) is not None

    def all(self) -> List[Customer]:
        return list(self._customers.values())

    def find_by_phone(self, phone: str) -> Optional[Customer]:
        for customer in self._customers.values():
            if customer.phone == phone:
                return customer
        return None

    def find_by_segment(self, segment: str) -> List[Customer]:
        value = CustomerSegment.parse(segment).value
        return [c for c in self._customers.values() if c.segment == value]

    def find_by_name(self, name_substring: str) -> List[Customer]:
        needle = name_substring.strip().lower()
        return [c for c in self._customers.values() if needle in c.name.lower()]

    def __len__(self) -> int:
        return len(self._customers)
