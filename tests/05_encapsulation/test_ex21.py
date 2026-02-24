"""Tests for Exercise 21: Setter Validation"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "05_encapsulation"))
from ex21_setter_validation import Student


class TestStudent(unittest.TestCase):
    """Tests for the Student class with validated grade property."""

    def test_valid_grade_stored(self):
        """A valid grade should be stored and retrievable."""
        s = Student(85)
        self.assertEqual(
            s.grade, 85,
            "Student.grade should return the grade set in __init__"
        )

    def test_grade_setter_update(self):
        """Setting grade to a new valid value should update it."""
        s = Student(85)
        s.grade = 95
        self.assertEqual(
            s.grade, 95,
            "Setting s.grade = 95 should update the grade to 95"
        )

    def test_grade_zero_is_valid(self):
        """Grade of 0 should be accepted (boundary)."""
        s = Student(0)
        self.assertEqual(
            s.grade, 0,
            "Grade of 0 is valid and should be accepted"
        )

    def test_grade_100_is_valid(self):
        """Grade of 100 should be accepted (boundary)."""
        s = Student(100)
        self.assertEqual(
            s.grade, 100,
            "Grade of 100 is valid and should be accepted"
        )

    def test_grade_over_100_raises_error(self):
        """Grade over 100 should raise ValueError."""
        with self.assertRaises(
            ValueError,
            msg="Setting grade to 150 should raise ValueError (above 100)"
        ):
            Student(150)

    def test_grade_negative_raises_error(self):
        """Negative grade should raise ValueError."""
        with self.assertRaises(
            ValueError,
            msg="Setting grade to -5 should raise ValueError (below 0)"
        ):
            Student(-5)

    def test_setter_raises_on_invalid_update(self):
        """Updating grade to an invalid value should raise ValueError."""
        s = Student(50)
        with self.assertRaises(
            ValueError,
            msg="Updating grade to 101 should raise ValueError"
        ):
            s.grade = 101

    def test_grade_unchanged_after_failed_set(self):
        """Grade should remain unchanged if setter raises ValueError."""
        s = Student(50)
        try:
            s.grade = -10
        except ValueError:
            pass
        self.assertEqual(
            s.grade, 50,
            "Grade should remain 50 after a failed attempt to set it to -10"
        )


if __name__ == "__main__":
    unittest.main()
