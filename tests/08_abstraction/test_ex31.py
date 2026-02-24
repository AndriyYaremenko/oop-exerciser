"""Tests for Exercise 31: Abstract Classes"""
import sys
import os
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "08_abstraction"))
from ex31_abstract_class import Shape


class TestAbstractShape(unittest.TestCase):
    """Tests that Shape is a proper abstract class."""

    def test_shape_cannot_be_instantiated(self):
        """Shape should not be instantiable because it has abstract methods."""
        with self.assertRaises(
            TypeError,
            msg="Instantiating Shape() directly should raise TypeError"
        ):
            Shape()

    def test_shape_is_abstract(self):
        """Shape should inherit from ABC."""
        self.assertTrue(
            issubclass(Shape, ABC),
            "Shape should inherit from ABC (Abstract Base Class)"
        )

    def test_shape_has_abstract_area(self):
        """Shape should have an abstract area method."""
        self.assertIn(
            "area", Shape.__abstractmethods__,
            "Shape should declare area() as an abstract method"
        )

    def test_shape_has_abstract_perimeter(self):
        """Shape should have an abstract perimeter method."""
        self.assertIn(
            "perimeter", Shape.__abstractmethods__,
            "Shape should declare perimeter() as an abstract method"
        )

    def test_concrete_subclass_can_be_created(self):
        """A subclass implementing all abstract methods should be instantiable."""
        class ConcreteShape(Shape):
            def area(self):
                return 0
            def perimeter(self):
                return 0
        try:
            s = ConcreteShape()
        except TypeError:
            self.fail(
                "A subclass that implements all abstract methods should be instantiable"
            )

    def test_partial_subclass_cannot_be_created(self):
        """A subclass missing an abstract method should not be instantiable."""
        class PartialShape(Shape):
            def area(self):
                return 0
            # perimeter not implemented
        with self.assertRaises(
            TypeError,
            msg="A subclass that only implements area() but not perimeter() "
                "should raise TypeError on instantiation"
        ):
            PartialShape()


if __name__ == "__main__":
    unittest.main()
