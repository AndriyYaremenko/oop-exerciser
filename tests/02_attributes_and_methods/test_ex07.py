"""Tests for Exercise 07: Method Parameters."""

import unittest

from ex07_method_parameters import Calculator


class TestMethodParameters(unittest.TestCase):
    """Tests that verify Calculator.add works with various inputs."""

    def setUp(self):
        """Create a Calculator instance for each test."""
        self.calc = Calculator()

    def test_add_positive_numbers(self):
        """add(2, 3) should return 5."""
        self.assertEqual(
            self.calc.add(2, 3),
            5,
            "add(2, 3) should return 5. Make sure you return a + b.",
        )

    def test_add_negative_and_positive(self):
        """add(-1, 1) should return 0."""
        self.assertEqual(
            self.calc.add(-1, 1),
            0,
            "add(-1, 1) should return 0. Your method should handle negatives.",
        )

    def test_add_zeros(self):
        """add(0, 0) should return 0."""
        self.assertEqual(
            self.calc.add(0, 0),
            0,
            "add(0, 0) should return 0.",
        )

    def test_add_large_numbers(self):
        """add(1000, 2000) should return 3000."""
        self.assertEqual(
            self.calc.add(1000, 2000),
            3000,
            "add(1000, 2000) should return 3000.",
        )

    def test_add_floats(self):
        """add(1.5, 2.5) should return 4.0."""
        self.assertAlmostEqual(
            self.calc.add(1.5, 2.5),
            4.0,
            msg="add(1.5, 2.5) should return 4.0. The + operator works on floats too.",
        )

    def test_add_returns_not_prints(self):
        """add should return a value, not just print it."""
        result = self.calc.add(1, 1)
        self.assertIsNotNone(
            result,
            "add() returned None. Make sure you use `return`, not `print`.",
        )


if __name__ == "__main__":
    unittest.main()
