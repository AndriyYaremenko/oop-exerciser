"""
Exercise 12: Alternative Constructor with @classmethod
========================================================

A `@classmethod` receives the *class itself* as its first argument (`cls`)
instead of an instance.  This is commonly used to provide alternative ways
to construct objects (factory methods).

Your task:
    1. Define a class called `Date` with `__init__(self, year, month, day)`
       that stores all three as instance attributes.
    2. Add a `@classmethod` called `from_string(cls, date_string)` that
       parses a string in "YYYY-MM-DD" format and returns a new `Date`
       instance.

Hint: Use `str.split("-")` and `int()` to convert the parts.

Example:
    >>> d = Date.from_string("2024-01-15")
    >>> d.year, d.month, d.day
    (2024, 1, 15)
"""

# TODO: Define a class Date with __init__(self, year, month, day).

# TODO: Add a @classmethod from_string(cls, date_string) that parses
#       "YYYY-MM-DD" and returns cls(year, month, day).
