"""Tests for M01 Core Kernel — async_manager."""

from __future__ import annotations

import unittest

from core.async_manager import AsyncManager


class AsyncManagerTests(unittest.TestCase):
    def test_submit_returns_result(self) -> None:
        manager = AsyncManager(2)
        future = manager.submit(lambda x: x * 2, 21)
        self.assertEqual(future.result(), 42)
        manager.shutdown()

    def test_map(self) -> None:
        manager = AsyncManager(2)
        self.assertEqual(manager.map(lambda x: x + 1, [1, 2, 3]), [2, 3, 4])
        manager.shutdown()

    def test_run_coroutine(self) -> None:
        async def coroutine():
            return 7

        self.assertEqual(AsyncManager.run_coroutine(coroutine()), 7)

    def test_invalid_workers_raises(self) -> None:
        with self.assertRaises(ValueError):
            AsyncManager(0)


if __name__ == "__main__":
    unittest.main()
