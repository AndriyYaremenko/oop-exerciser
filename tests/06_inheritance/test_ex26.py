"""Tests for Exercise 26: Method Resolution Order (MRO)"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "06_inheritance"))
from ex26_mro import A, B, C, D, mro_list


class TestMRO(unittest.TestCase):
    """Tests for the diamond inheritance MRO exercise."""

    def test_a_who(self):
        """A.who() should return 'A'."""
        self.assertEqual(
            A().who(), "A",
            "A.who() should return 'A'"
        )

    def test_b_who(self):
        """B.who() should return 'B'."""
        self.assertEqual(
            B().who(), "B",
            "B.who() should return 'B'"
        )

    def test_c_who(self):
        """C.who() should return 'C'."""
        self.assertEqual(
            C().who(), "C",
            "C.who() should return 'C'"
        )

    def test_d_who_uses_mro(self):
        """D.who() should return 'B' (first in MRO after D)."""
        self.assertEqual(
            D().who(), "B",
            "D.who() should return 'B' because B comes first in the MRO"
        )

    def test_mro_list_correct(self):
        """mro_list should be ['D', 'B', 'C', 'A', 'object']."""
        self.assertEqual(
            mro_list, ["D", "B", "C", "A", "object"],
            "mro_list should be ['D', 'B', 'C', 'A', 'object'] "
            "(the C3 linearization of the diamond hierarchy)"
        )

    def test_d_inherits_from_b_and_c(self):
        """D should be a subclass of both B and C."""
        self.assertTrue(
            issubclass(D, B) and issubclass(D, C),
            "D should be a subclass of both B and C"
        )

    def test_b_and_c_inherit_from_a(self):
        """B and C should both inherit from A."""
        self.assertTrue(
            issubclass(B, A) and issubclass(C, A),
            "Both B and C should be subclasses of A"
        )


if __name__ == "__main__":
    unittest.main()
