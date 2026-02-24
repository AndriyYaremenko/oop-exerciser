"""
Exercise 11: Validation in __init__
=====================================

A constructor is the perfect place to validate data.  If the data is
invalid, raise an exception so the object is never created in a bad state.

Your task:
    Define a class called `Age` with `__init__(self, value)`.
    - Store `value` as `self.value`.
    - If `value < 0` or `value > 150`, raise a `ValueError` with a
      descriptive message.

Example:
    >>> a = Age(25)
    >>> a.value
    25
    >>> Age(-1)   # raises ValueError
    >>> Age(200)  # raises ValueError
"""

# TODO: Define a class Age with __init__(self, value).
#       Raise ValueError if value is less than 0 or greater than 150.
#       Otherwise store self.value = value.
