"""Tests for Exercise 41: Comparison Operators with total_ordering"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex41_comparison import Student


class TestStudentComparison(unittest.TestCase):
    """Tests for the Student class with comparison operators."""

    def test_attributes_stored(self):
        """Student should store name and gpa."""
        s = Student("Alice", 3.5)
        self.assertEqual(s.name, "Alice", "Student.name should be stored")
        self.assertEqual(s.gpa, 3.5, "Student.gpa should be stored")

    def test_equal_by_gpa(self):
        """Students with the same GPA should be equal."""
        s1 = Student("Alice", 3.5)
        s2 = Student("Bob", 3.5)
        self.assertEqual(
            s1, s2,
            "Students with the same GPA should be equal regardless of name"
        )

    def test_not_equal_different_gpa(self):
        """Students with different GPAs should not be equal."""
        s1 = Student("Alice", 3.5)
        s2 = Student("Bob", 3.9)
        self.assertNotEqual(
            s1, s2,
            "Students with different GPAs should not be equal"
        )

    def test_less_than(self):
        """A Student with lower GPA should be less than one with higher GPA."""
        s1 = Student("Alice", 3.0)
        s2 = Student("Bob", 3.9)
        self.assertTrue(
            s1 < s2,
            "Student with GPA 3.0 should be less than Student with GPA 3.9"
        )

    def test_greater_than(self):
        """total_ordering should provide __gt__ from __lt__ and __eq__."""
        s1 = Student("Alice", 3.9)
        s2 = Student("Bob", 3.0)
        self.assertTrue(
            s1 > s2,
            "Student with GPA 3.9 should be greater than Student with GPA 3.0"
        )

    def test_less_than_or_equal(self):
        """total_ordering should provide __le__."""
        s1 = Student("Alice", 3.5)
        s2 = Student("Bob", 3.5)
        self.assertTrue(
            s1 <= s2,
            "Students with equal GPA should satisfy <="
        )

    def test_greater_than_or_equal(self):
        """total_ordering should provide __ge__."""
        s1 = Student("Alice", 4.0)
        s2 = Student("Bob", 3.5)
        self.assertTrue(
            s1 >= s2,
            "Student with GPA 4.0 should satisfy >= compared to GPA 3.5"
        )

    def test_sortable(self):
        """Students should be sortable by GPA."""
        students = [Student("C", 3.0), Student("A", 4.0), Student("B", 3.5)]
        names = [s.name for s in sorted(students)]
        self.assertEqual(
            names, ["C", "B", "A"],
            "sorted() should order students by GPA ascending"
        )


if __name__ == "__main__":
    unittest.main()
