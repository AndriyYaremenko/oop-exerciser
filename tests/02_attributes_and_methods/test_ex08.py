"""Tests for Exercise 08: Return Values & __init__."""

import math
import unittest

from ex08_return_values import Circle


class TestReturnValues(unittest.TestCase):
    """Tests that verify Circle stores radius and computes area correctly."""

    def test_circle_stores_radius(self):
        """Circle should store the radius passed to __init__."""
        c = Circle(5)
        self.assertEqual(
            c.radius,
            5,
            "Circle(5).radius should be 5. Store it with `self.radius = radius`.",
        )

    def test_area_unit_circle(self):
        """Circle(1).area() should be approximately pi (3.14159...)."""
        c = Circle(1)
        self.assertAlmostEqual(
            c.area(),
            math.pi,
            places=4,
            msg="Circle(1).area() should be approximately 3.14159. "
            "Use math.pi * self.radius ** 2.",
        )

    def test_area_radius_five(self):
        """Circle(5).area() should be approximately 78.5398."""
        c = Circle(5)
        self.assertAlmostEqual(
            c.area(),
            math.pi * 25,
            places=4,
            msg="Circle(5).area() should be approximately 78.5398.",
        )

    def test_area_radius_zero(self):
        """Circle(0).area() should be 0."""
        c = Circle(0)
        self.assertAlmostEqual(
            c.area(),
            0.0,
            places=4,
            msg="Circle(0).area() should be 0.0.",
        )

    def test_area_returns_float(self):
        """area() should return a numeric value, not None."""
        c = Circle(3)
        result = c.area()
        self.assertIsNotNone(
            result,
            "area() returned None. Use `return`, not `print`.",
        )
        self.assertIsInstance(
            result,
            float,
            "area() should return a float (math.pi produces a float).",
        )


if __name__ == "__main__":
    unittest.main()
