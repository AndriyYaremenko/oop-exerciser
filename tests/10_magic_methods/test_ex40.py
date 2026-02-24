"""Tests for Exercise 40: __eq__ and __hash__"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex40_eq_hash import Point


class TestPointEqHash(unittest.TestCase):
    """Tests for the Point class __eq__ and __hash__ methods."""

    def test_attributes_stored(self):
        """Point should store x and y attributes."""
        p = Point(3, 4)
        self.assertEqual(p.x, 3, "Point.x should store the value passed to __init__")
        self.assertEqual(p.y, 4, "Point.y should store the value passed to __init__")

    def test_equal_points(self):
        """Two Points with the same x, y should be equal."""
        p1 = Point(1, 2)
        p2 = Point(1, 2)
        self.assertEqual(
            p1, p2,
            "Point(1, 2) should equal Point(1, 2)"
        )

    def test_unequal_points(self):
        """Two Points with different coordinates should not be equal."""
        p1 = Point(1, 2)
        p2 = Point(3, 4)
        self.assertNotEqual(
            p1, p2,
            "Point(1, 2) should not equal Point(3, 4)"
        )

    def test_hash_equal_for_equal_points(self):
        """Equal Points must have the same hash value."""
        p1 = Point(5, 10)
        p2 = Point(5, 10)
        self.assertEqual(
            hash(p1), hash(p2),
            "Equal Points must produce the same hash value"
        )

    def test_usable_as_dict_key(self):
        """Points should be usable as dictionary keys."""
        p1 = Point(1, 2)
        p2 = Point(1, 2)
        d = {p1: "A"}
        self.assertEqual(
            d[p2], "A",
            "Equal Points should map to the same dict key"
        )

    def test_usable_in_set(self):
        """Equal Points should collapse into one set element."""
        p1 = Point(1, 2)
        p2 = Point(1, 2)
        s = {p1, p2}
        self.assertEqual(
            len(s), 1,
            "A set should contain only one element for two equal Points"
        )

    def test_different_points_different_hash(self):
        """Different Points should (likely) have different hashes."""
        p1 = Point(1, 2)
        p2 = Point(2, 1)
        # Not guaranteed but highly likely for these simple values
        self.assertNotEqual(
            hash(p1), hash(p2),
            "Different Points should generally produce different hash values"
        )


if __name__ == "__main__":
    unittest.main()
