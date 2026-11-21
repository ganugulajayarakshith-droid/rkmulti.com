"""Tests for M52 Support — rating_review."""

from __future__ import annotations

import unittest

from modules.m52_support.rating_review import RatingReview


class RatingReviewTests(unittest.TestCase):
    def test_valid(self) -> None:
        review = RatingReview("c1", 5, review="Great")
        self.assertEqual(review.rating, 5)

    def test_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            RatingReview("c1", 6)

    def test_non_integer_raises(self) -> None:
        with self.assertRaises(ValueError):
            RatingReview("c1", "4")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
