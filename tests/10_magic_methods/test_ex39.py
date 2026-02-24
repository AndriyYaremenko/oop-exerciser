"""Tests for Exercise 39: __str__ and __repr__"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex39_str_repr import Book


class TestBookStrRepr(unittest.TestCase):
    """Tests for the Book class __str__ and __repr__ methods."""

    def test_title_stored(self):
        """Book should store the title attribute."""
        b = Book("1984", "Orwell")
        self.assertEqual(
            b.title, "1984",
            "Book.title should store the value passed to __init__"
        )

    def test_author_stored(self):
        """Book should store the author attribute."""
        b = Book("1984", "Orwell")
        self.assertEqual(
            b.author, "Orwell",
            "Book.author should store the value passed to __init__"
        )

    def test_str_format(self):
        """str(Book) should return '{title} by {author}'."""
        b = Book("1984", "Orwell")
        self.assertEqual(
            str(b), "1984 by Orwell",
            "__str__ should return '{title} by {author}'"
        )

    def test_repr_format(self):
        """repr(Book) should return \"Book('{title}', '{author}')\"."""
        b = Book("1984", "Orwell")
        self.assertEqual(
            repr(b), "Book('1984', 'Orwell')",
            "__repr__ should return \"Book('{title}', '{author}')\""
        )

    def test_str_different_values(self):
        """__str__ should work with any title and author combination."""
        b = Book("Dune", "Herbert")
        self.assertEqual(
            str(b), "Dune by Herbert",
            "__str__ should use the actual title and author values"
        )

    def test_repr_different_values(self):
        """__repr__ should work with any title and author combination."""
        b = Book("Dune", "Herbert")
        self.assertEqual(
            repr(b), "Book('Dune', 'Herbert')",
            "__repr__ should use the actual title and author values"
        )


if __name__ == "__main__":
    unittest.main()
