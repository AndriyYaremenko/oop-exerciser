"""Tests for Exercise 48: Mini-Project — Library System"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex48_library_system import Book, Member, Library


class TestBook(unittest.TestCase):
    """Tests for the Book class."""

    def test_attributes_stored(self):
        """Book should store title, author, and isbn."""
        b = Book("1984", "Orwell", "111")
        self.assertEqual(b.title, "1984", "Book.title should be stored")
        self.assertEqual(b.author, "Orwell", "Book.author should be stored")
        self.assertEqual(b.isbn, "111", "Book.isbn should be stored")

    def test_is_available_default_true(self):
        """A new Book should be available by default."""
        b = Book("1984", "Orwell", "111")
        self.assertTrue(
            b.is_available,
            "Book.is_available should default to True"
        )


class TestMember(unittest.TestCase):
    """Tests for the Member class."""

    def test_attributes_stored(self):
        """Member should store name and member_id."""
        m = Member("Alice", "M1")
        self.assertEqual(m.name, "Alice", "Member.name should be stored")
        self.assertEqual(m.member_id, "M1", "Member.member_id should be stored")

    def test_borrowed_books_starts_empty(self):
        """A new Member should have an empty borrowed_books list."""
        m = Member("Alice", "M1")
        self.assertEqual(
            m.borrowed_books, [],
            "Member.borrowed_books should start as an empty list"
        )


class TestLibrary(unittest.TestCase):
    """Tests for the Library class."""

    def test_name_stored(self):
        """Library should store its name."""
        lib = Library("City Library")
        self.assertEqual(lib.name, "City Library", "Library.name should be stored")

    def test_add_book(self):
        """add_book() should add a book to the library."""
        lib = Library("Lib")
        lib.add_book(Book("1984", "Orwell", "111"))
        self.assertEqual(
            len(lib.books), 1,
            "add_book() should append the book to the books list"
        )

    def test_register_member(self):
        """register_member() should add a member to the library."""
        lib = Library("Lib")
        lib.register_member(Member("Alice", "M1"))
        self.assertEqual(
            len(lib.members), 1,
            "register_member() should append the member to the members list"
        )

    def test_borrow_book_success(self):
        """borrow_book() should mark the book unavailable and add to member's list."""
        lib = Library("Lib")
        book = Book("1984", "Orwell", "111")
        member = Member("Alice", "M1")
        lib.add_book(book)
        lib.register_member(member)
        lib.borrow_book("M1", "111")
        self.assertFalse(
            book.is_available,
            "After borrowing, Book.is_available should be False"
        )
        self.assertIn(
            book, member.borrowed_books,
            "The book should appear in the member's borrowed_books list"
        )

    def test_borrow_unavailable_book_raises(self):
        """borrow_book() should raise ValueError if the book is not available."""
        lib = Library("Lib")
        book = Book("1984", "Orwell", "111")
        lib.add_book(book)
        lib.register_member(Member("Alice", "M1"))
        lib.register_member(Member("Bob", "M2"))
        lib.borrow_book("M1", "111")
        with self.assertRaises(ValueError,
                               msg="Borrowing an unavailable book should raise ValueError"):
            lib.borrow_book("M2", "111")

    def test_return_book(self):
        """return_book() should mark the book available and remove from member's list."""
        lib = Library("Lib")
        book = Book("1984", "Orwell", "111")
        member = Member("Alice", "M1")
        lib.add_book(book)
        lib.register_member(member)
        lib.borrow_book("M1", "111")
        lib.return_book("M1", "111")
        self.assertTrue(
            book.is_available,
            "After returning, Book.is_available should be True"
        )
        self.assertNotIn(
            book, member.borrowed_books,
            "The book should be removed from the member's borrowed_books list"
        )

    def test_borrow_after_return(self):
        """A returned book should be borrowable again."""
        lib = Library("Lib")
        lib.add_book(Book("1984", "Orwell", "111"))
        lib.register_member(Member("Alice", "M1"))
        lib.borrow_book("M1", "111")
        lib.return_book("M1", "111")
        # Should not raise
        lib.borrow_book("M1", "111")
        self.assertFalse(
            lib.books[0].is_available,
            "A re-borrowed book should be marked unavailable again"
        )


if __name__ == "__main__":
    unittest.main()
