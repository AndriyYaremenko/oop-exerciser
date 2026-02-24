"""Tests for Exercise 42: Arithmetic Dunder Methods"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex42_arithmetic import Vector


class TestVectorArithmetic(unittest.TestCase):
    """Tests for the Vector class arithmetic operations."""

    def test_attributes_stored(self):
        """Vector should store x and y attributes."""
        v = Vector(3, 4)
        self.assertEqual(v.x, 3, "Vector.x should be stored")
        self.assertEqual(v.y, 4, "Vector.y should be stored")

    def test_repr(self):
        """repr(Vector) should return 'Vector({x}, {y})'."""
        v = Vector(1, 2)
        self.assertEqual(
            repr(v), "Vector(1, 2)",
            "__repr__ should return 'Vector({x}, {y})'"
        )

    def test_add(self):
        """Vector + Vector should return a new Vector with summed components."""
        v1 = Vector(1, 2)
        v2 = Vector(3, 4)
        result = v1 + v2
        self.assertEqual(
            repr(result), "Vector(4, 6)",
            "Vector(1,2) + Vector(3,4) should produce Vector(4, 6)"
        )

    def test_add_returns_new_instance(self):
        """Addition should return a new Vector, not modify the originals."""
        v1 = Vector(1, 2)
        v2 = Vector(3, 4)
        result = v1 + v2
        self.assertIsNot(
            result, v1,
            "__add__ should return a new Vector instance"
        )

    def test_sub(self):
        """Vector - Vector should return a new Vector with subtracted components."""
        v1 = Vector(5, 7)
        v2 = Vector(2, 3)
        result = v1 - v2
        self.assertEqual(
            repr(result), "Vector(3, 4)",
            "Vector(5,7) - Vector(2,3) should produce Vector(3, 4)"
        )

    def test_mul_scalar(self):
        """Vector * scalar should return a new Vector with scaled components."""
        v = Vector(2, 3)
        result = v * 3
        self.assertEqual(
            repr(result), "Vector(6, 9)",
            "Vector(2,3) * 3 should produce Vector(6, 9)"
        )

    def test_mul_by_zero(self):
        """Vector * 0 should produce a zero vector."""
        v = Vector(5, 10)
        result = v * 0
        self.assertEqual(
            repr(result), "Vector(0, 0)",
            "Vector(5,10) * 0 should produce Vector(0, 0)"
        )

    def test_add_negative_components(self):
        """Addition should work with negative components."""
        v1 = Vector(-1, -2)
        v2 = Vector(1, 2)
        result = v1 + v2
        self.assertEqual(
            repr(result), "Vector(0, 0)",
            "Vector(-1,-2) + Vector(1,2) should produce Vector(0, 0)"
        )


if __name__ == "__main__":
    unittest.main()
