"""Tests for Exercise 19: Name Mangling (Double Underscore)"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "05_encapsulation"))
from ex19_name_mangling import Secret


class TestSecret(unittest.TestCase):
    """Tests for the Secret class demonstrating name mangling."""

    def test_reveal_returns_code(self):
        """reveal() should return the stored code."""
        s = Secret("abc123")
        self.assertEqual(
            s.reveal(), "abc123",
            "reveal() should return the code passed to __init__"
        )

    def test_double_underscore_not_directly_accessible(self):
        """Accessing obj.__code should raise AttributeError due to name mangling."""
        s = Secret("abc123")
        with self.assertRaises(
            AttributeError,
            msg="Accessing s.__code should raise AttributeError because of name mangling"
        ):
            _ = s.__code

    def test_name_mangled_attribute_accessible(self):
        """The mangled name _Secret__code should be accessible."""
        s = Secret("abc123")
        self.assertEqual(
            s._Secret__code, "abc123",
            "_Secret__code should be accessible (name mangling transforms __code)"
        )

    def test_reveal_with_different_value(self):
        """reveal() should work with various types of code values."""
        s = Secret(42)
        self.assertEqual(
            s.reveal(), 42,
            "reveal() should return whatever value was passed as the code"
        )

    def test_reveal_with_empty_string(self):
        """reveal() should handle an empty string code."""
        s = Secret("")
        self.assertEqual(
            s.reveal(), "",
            "reveal() should work with an empty string"
        )


if __name__ == "__main__":
    unittest.main()
