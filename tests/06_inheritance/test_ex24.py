"""Tests for Exercise 24: Method Overriding"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "06_inheritance"))
from ex24_method_overriding import Shape, Rectangle


class TestMethodOverriding(unittest.TestCase):
    """Tests for Shape and Rectangle method overriding."""

    def test_shape_area_returns_zero(self):
        """Shape.area() should return 0 as a default."""
        s = Shape()
        self.assertEqual(
            s.area(), 0,
            "Shape.area() should return 0"
        )

    def test_rectangle_area(self):
        """Rectangle.area() should return width * height."""
        r = Rectangle(5, 3)
        self.assertEqual(
            r.area(), 15,
            "Rectangle(5, 3).area() should return 15"
        )

    def test_rectangle_area_square(self):
        """Rectangle with equal sides should compute area correctly."""
        r = Rectangle(4, 4)
        self.assertEqual(
            r.area(), 16,
            "Rectangle(4, 4).area() should return 16"
        )

    def test_rectangle_is_shape(self):
        """Rectangle should be an instance of Shape."""
        r = Rectangle(5, 3)
        self.assertIsInstance(
            r, Shape,
            "Rectangle should be an instance of Shape"
        )

    def test_rectangle_stores_dimensions(self):
        """Rectangle should store width and height attributes."""
        r = Rectangle(5, 3)
        self.assertEqual(r.width, 5, "Rectangle.width should be 5")
        self.assertEqual(r.height, 3, "Rectangle.height should be 3")


if __name__ == "__main__":
    unittest.main()
