"""
Exercise 48: Mini-Project — Library System

Build a small library management system using classes and composition.

Requirements:
    - Class `Book` with:
        - __init__(self, title, author, isbn)
        - Property is_available (default True), backed by a private attribute
    - Class `Member` with:
        - __init__(self, name, member_id)
        - borrowed_books: an empty list initialised in __init__
    - Class `Library` with:
        - __init__(self, name) plus empty books and members lists
        - add_book(self, book) — appends book to the books list
        - register_member(self, member) — appends member to the members list
        - borrow_book(self, member_id, isbn):
            * Find the book by isbn and the member by member_id
            * If the book is not available, raise ValueError("Book not available")
            * If the book or member is not found, raise ValueError
            * Mark the book as unavailable and add it to the member's borrowed_books
        - return_book(self, member_id, isbn):
            * Find the book and member
            * Mark the book as available, remove from member's borrowed_books

Example:
    >>> lib = Library("City Library")
    >>> lib.add_book(Book("1984", "Orwell", "111"))
    >>> lib.register_member(Member("Alice", "M1"))
    >>> lib.borrow_book("M1", "111")
    >>> lib.books[0].is_available
    False
"""


# TODO: Define the Book class
# FIXME: Implement __init__ with title, author, isbn and is_available = True


# TODO: Define the Member class
# FIXME: Implement __init__ with name, member_id, and an empty borrowed_books list


# TODO: Define the Library class
# FIXME: Implement __init__ with name, books, and members
# FIXME: Implement add_book and register_member
# FIXME: Implement borrow_book with validation and state changes
# FIXME: Implement return_book with state changes
