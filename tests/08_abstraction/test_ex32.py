"""Tests for Exercise 32: Implementing Abstract Classes"""
import sys
import os
import math
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "08_abstraction"))
from ex32_implement_abstract import Shape, Circle, Rectangle


class TestCircle(unittest.TestCase):
    """Tests for the Circle concrete class."""

    def test_circle_area(self):
        """Circle area should be pi * r^2."""
        c = Circle(5)
        self.assertAlmostEqual(
            c.area(), math.pi * 25,
            msg="Circle(5).area() should be math.pi * 25"
        )

    def test_circle_perimeter(self):
        """Circle perimeter should be 2 * pi * r."""
        c = Circle(5)
        self.assertAlmostEqual(
            c.perimeter(), 2 * math.pi * 5,
            msg="Circle(5).perimeter() should be 2 * math.pi * 5"
        )

    def test_circle_unit(self):
        """Circle with radius 1 should have area pi and perimeter 2*pi."""
        c = Circle(1)
        self.assertAlmostEqual(c.area(), math.pi, msg="Circle(1).area() should be pi")
        self.assertAlmostEqual(
            c.perimeter(), 2 * math.pi,
            msg="Circle(1).perimeter() should be 2*pi"
        )

    def test_circle_is_shape(self):
        """Circle should be a subclass of Shape."""
        self.assertTrue(
            issubclass(Circle, Shape),
            "Circle should inherit from Shape"
        )


class TestRectangle(unittest.TestCase):
    """Tests for the Rectangle concrete class."""

    def test_rectangle_area(self):
        """Rectangle area should be width * height."""
        r = Rectangle(4, 3)
        self.assertEqual(
            r.area(), 12,
            "Rectangle(4, 3).area() should be 12"
        )

    def test_rectangle_perimeter(self):
        """Rectangle perimeter should be 2 * (width + height)."""
        r = Rectangle(4, 3)
        self.assertEqual(
            r.perimeter(), 14,
            "Rectangle(4, 3).perimeter() should be 14"
        )

    def test_rectangle_square(self):
        """Square-like rectangle should compute correctly."""
        r = Rectangle(5, 5)
        self.assertEqual(r.area(), 25, "Rectangle(5, 5).area() should be 25")
        self.assertEqual(r.perimeter(), 20, "Rectangle(5, 5).perimeter() should be 20")

    def test_rectangle_is_shape(self):
        """Rectangle should be a subclass of Shape."""
        self.assertTrue(
            issubclass(Rectangle, Shape),
            "Rectangle should inherit from Shape"
        )


class TestShapeAbstract(unittest.TestCase):
    """Tests that Shape is abstract."""

    def test_shape_cannot_be_instantiated(self):
        """Shape should not be directly instantiable."""
        with self.assertRaises(
            TypeError,
            msg="Shape is abstract and should not be instantiable"
        ):
            Shape()


if __name__ == "__main__":
    unittest.main()
