"""Tests for Exercise 25: Multiple Inheritance"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "06_inheritance"))
from ex25_multiple_inheritance import Flyable, Swimmable, Duck


class TestMultipleInheritance(unittest.TestCase):
    """Tests for Flyable, Swimmable, and Duck multiple inheritance."""

    def test_flyable_fly(self):
        """Flyable.fly() should return 'Flying!'."""
        f = Flyable()
        self.assertEqual(
            f.fly(), "Flying!",
            "Flyable.fly() should return 'Flying!'"
        )

    def test_swimmable_swim(self):
        """Swimmable.swim() should return 'Swimming!'."""
        s = Swimmable()
        self.assertEqual(
            s.swim(), "Swimming!",
            "Swimmable.swim() should return 'Swimming!'"
        )

    def test_duck_can_fly(self):
        """Duck should inherit fly() from Flyable."""
        d = Duck()
        self.assertEqual(
            d.fly(), "Flying!",
            "Duck.fly() should return 'Flying!' (inherited from Flyable)"
        )

    def test_duck_can_swim(self):
        """Duck should inherit swim() from Swimmable."""
        d = Duck()
        self.assertEqual(
            d.swim(), "Swimming!",
            "Duck.swim() should return 'Swimming!' (inherited from Swimmable)"
        )

    def test_duck_is_flyable(self):
        """Duck should be an instance of Flyable."""
        d = Duck()
        self.assertIsInstance(
            d, Flyable,
            "Duck should be an instance of Flyable"
        )

    def test_duck_is_swimmable(self):
        """Duck should be an instance of Swimmable."""
        d = Duck()
        self.assertIsInstance(
            d, Swimmable,
            "Duck should be an instance of Swimmable"
        )


if __name__ == "__main__":
    unittest.main()
