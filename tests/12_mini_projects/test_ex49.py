"""Tests for Exercise 49: Mini-Project — Shape Hierarchy"""
import sys
import os
import math
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex49_shape_hierarchy import Shape, Circle, Rectangle, Triangle, sort_by_area


class TestShape(unittest.TestCase):
    """Tests for the abstract Shape class."""

    def test_is_abstract(self):
        """Shape should be an abstract base class."""
        self.assertTrue(
            issubclass(Shape, ABC),
            "Shape should inherit from ABC"
        )

    def test_cannot_instantiate(self):
        """Shape should not be directly instantiable."""
        with self.assertRaises(TypeError,
                               msg="Instantiating an abstract class should raise TypeError"):
            Shape()


class TestCircle(unittest.TestCase):
    """Tests for the Circle class."""

    def test_area(self):
        """Circle area should be pi * r^2."""
        c = Circle(5)
        self.assertAlmostEqual(
            c.area(), math.pi * 25,
            msg="Circle(5).area() should be pi * 25"
        )

    def test_perimeter(self):
        """Circle perimeter should be 2 * pi * r."""
        c = Circle(5)
        self.assertAlmostEqual(
            c.perimeter(), 2 * math.pi * 5,
            msg="Circle(5).perimeter() should be 2 * pi * 5"
        )

    def test_is_shape(self):
        """Circle should be a subclass of Shape."""
        self.assertTrue(
            issubclass(Circle, Shape),
            "Circle should inherit from Shape"
        )


class TestRectangle(unittest.TestCase):
    """Tests for the Rectangle class."""

    def test_area(self):
        """Rectangle area should be width * height."""
        r = Rectangle(3, 4)
        self.assertAlmostEqual(
            r.area(), 12,
            msg="Rectangle(3, 4).area() should be 12"
        )

    def test_perimeter(self):
        """Rectangle perimeter should be 2 * (width + height)."""
        r = Rectangle(3, 4)
        self.assertAlmostEqual(
            r.perimeter(), 14,
            msg="Rectangle(3, 4).perimeter() should be 14"
        )

    def test_is_shape(self):
        """Rectangle should be a subclass of Shape."""
        self.assertTrue(
            issubclass(Rectangle, Shape),
            "Rectangle should inherit from Shape"
        )


class TestTriangle(unittest.TestCase):
    """Tests for the Triangle class."""

    def test_perimeter(self):
        """Triangle perimeter should be a + b + c."""
        t = Triangle(3, 4, 5)
        self.assertAlmostEqual(
            t.perimeter(), 12,
            msg="Triangle(3, 4, 5).perimeter() should be 12"
        )

    def test_area_right_triangle(self):
        """Triangle(3, 4, 5) area via Heron's formula should be 6."""
        t = Triangle(3, 4, 5)
        self.assertAlmostEqual(
            t.area(), 6.0,
            msg="Triangle(3, 4, 5).area() should be 6.0 (Heron's formula)"
        )

    def test_area_equilateral(self):
        """Equilateral triangle with side 2: area = sqrt(3)."""
        t = Triangle(2, 2, 2)
        expected = math.sqrt(3)
        self.assertAlmostEqual(
            t.area(), expected,
            msg=f"Triangle(2, 2, 2).area() should be approximately {expected}"
        )

    def test_is_shape(self):
        """Triangle should be a subclass of Shape."""
        self.assertTrue(
            issubclass(Triangle, Shape),
            "Triangle should inherit from Shape"
        )


class TestSortByArea(unittest.TestCase):
    """Tests for the sort_by_area function."""

    def test_sort_order(self):
        """sort_by_area should return shapes sorted by area ascending."""
        shapes = [Circle(5), Rectangle(3, 4), Triangle(3, 4, 5)]
        sorted_shapes = sort_by_area(shapes)
        areas = [s.area() for s in sorted_shapes]
        self.assertEqual(
            areas, sorted(areas),
            "sort_by_area() should return shapes in ascending area order"
        )

    def test_returns_new_list(self):
        """sort_by_area should return a new list, not modify the original."""
        shapes = [Circle(5), Rectangle(3, 4)]
        sorted_shapes = sort_by_area(shapes)
        self.assertIsNot(
            sorted_shapes, shapes,
            "sort_by_area() should return a new list"
        )

    def test_comparison_operator(self):
        """Shapes should support < comparison by area."""
        small = Rectangle(1, 1)
        large = Circle(10)
        self.assertTrue(
            small < large,
            "A shape with smaller area should be less than one with larger area"
        )

    def test_empty_list(self):
        """sort_by_area with an empty list should return an empty list."""
        self.assertEqual(
            sort_by_area([]), [],
            "sort_by_area([]) should return []"
        )


if __name__ == "__main__":
    unittest.main()
