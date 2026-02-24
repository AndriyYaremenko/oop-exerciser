"""Tests for Exercise 11: Validation in __init__."""

import unittest

from ex11_init_validation import Age


class TestInitValidation(unittest.TestCase):
    """Tests that verify Age validates its input correctly."""

    def test_valid_age(self):
        """Age(25) should store value 25."""
        a = Age(25)
        self.assertEqual(
            a.value,
            25,
            "Age(25).value should be 25. Store it with self.value = value.",
        )

    def test_zero_is_valid(self):
        """Age(0) should be accepted (boundary case)."""
        a = Age(0)
        self.assertEqual(
            a.value,
            0,
            "Age(0) should be valid. Zero is a valid age.",
        )

    def test_150_is_valid(self):
        """Age(150) should be accepted (boundary case)."""
        a = Age(150)
        self.assertEqual(
            a.value,
            150,
            "Age(150) should be valid. 150 is the upper boundary.",
        )

    def test_negative_raises_value_error(self):
        """Age(-1) should raise ValueError."""
        with self.assertRaises(
            ValueError,
            msg="Age(-1) should raise ValueError. "
            "Add a check: if value < 0, raise ValueError.",
        ):
            Age(-1)

    def test_above_150_raises_value_error(self):
        """Age(151) should raise ValueError."""
        with self.assertRaises(
            ValueError,
            msg="Age(151) should raise ValueError. "
            "Add a check: if value > 150, raise ValueError.",
        ):
            Age(151)

    def test_large_negative_raises_value_error(self):
        """Age(-100) should raise ValueError."""
        with self.assertRaises(ValueError):
            Age(-100)

    def test_very_large_raises_value_error(self):
        """Age(999) should raise ValueError."""
        with self.assertRaises(ValueError):
            Age(999)


if __name__ == "__main__":
    unittest.main()
