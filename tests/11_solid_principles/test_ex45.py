"""Tests for Exercise 45: Open/Closed Principle"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex45_open_closed import Discount, PercentDiscount, FixedDiscount, calculate_total


class TestDiscount(unittest.TestCase):
    """Tests for the base Discount class."""

    def test_apply_returns_price_unchanged(self):
        """Base Discount.apply() should return the price unchanged."""
        d = Discount()
        self.assertEqual(
            d.apply(100), 100,
            "Base Discount.apply() should return the original price"
        )


class TestPercentDiscount(unittest.TestCase):
    """Tests for the PercentDiscount class."""

    def test_ten_percent(self):
        """10% discount on 100 should give 90."""
        d = PercentDiscount(10)
        self.assertAlmostEqual(
            d.apply(100), 90.0,
            msg="PercentDiscount(10).apply(100) should return 90.0"
        )

    def test_fifty_percent(self):
        """50% discount on 80 should give 40."""
        d = PercentDiscount(50)
        self.assertAlmostEqual(
            d.apply(80), 40.0,
            msg="PercentDiscount(50).apply(80) should return 40.0"
        )

    def test_is_subclass_of_discount(self):
        """PercentDiscount should inherit from Discount."""
        self.assertTrue(
            issubclass(PercentDiscount, Discount),
            "PercentDiscount should be a subclass of Discount"
        )


class TestFixedDiscount(unittest.TestCase):
    """Tests for the FixedDiscount class."""

    def test_fixed_amount(self):
        """Fixed discount of 15 on 100 should give 85."""
        d = FixedDiscount(15)
        self.assertEqual(
            d.apply(100), 85,
            "FixedDiscount(15).apply(100) should return 85"
        )

    def test_fixed_exceeds_price(self):
        """Fixed discount exceeding price should return 0, not negative."""
        d = FixedDiscount(200)
        self.assertEqual(
            d.apply(50), 0,
            "FixedDiscount should return max(0, price - amount), never negative"
        )

    def test_is_subclass_of_discount(self):
        """FixedDiscount should inherit from Discount."""
        self.assertTrue(
            issubclass(FixedDiscount, Discount),
            "FixedDiscount should be a subclass of Discount"
        )


class TestCalculateTotal(unittest.TestCase):
    """Tests for the calculate_total function."""

    def test_no_discounts(self):
        """No discounts should return the original price."""
        self.assertEqual(
            calculate_total(100, []), 100,
            "calculate_total with no discounts should return the original price"
        )

    def test_single_percent_discount(self):
        """Single percent discount should be applied."""
        result = calculate_total(100, [PercentDiscount(10)])
        self.assertAlmostEqual(
            result, 90.0,
            msg="10% off 100 should give 90"
        )

    def test_sequential_discounts(self):
        """Discounts should be applied sequentially."""
        discounts = [PercentDiscount(10), FixedDiscount(5)]
        result = calculate_total(100, discounts)
        self.assertAlmostEqual(
            result, 85.0,
            msg="10% off 100 = 90, then 90 - 5 = 85"
        )

    def test_sequential_order_matters(self):
        """Reversing discount order may give a different result."""
        discounts = [FixedDiscount(5), PercentDiscount(10)]
        result = calculate_total(100, discounts)
        self.assertAlmostEqual(
            result, 85.5,
            msg="100 - 5 = 95, then 10% off 95 = 85.5"
        )


if __name__ == "__main__":
    unittest.main()
