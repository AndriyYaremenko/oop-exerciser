"""
Exercise 19: Name Mangling (Double Underscore)

Create a class called `Secret` that uses Python's name mangling mechanism.

Requirements:
    - __init__(self, __code) stores the code using double-underscore prefix,
      triggering Python's name mangling
    - reveal(self) returns the stored code value

Name mangling transforms __attribute into _ClassName__attribute, making it
harder (but not impossible) to access from outside the class.

Example:
    >>> s = Secret("abc123")
    >>> s.reveal()
    'abc123'
    >>> s.__code            # raises AttributeError
    >>> s._Secret__code     # works due to name mangling
    'abc123'
"""


# TODO: Define the Secret class
# FIXME: Implement __init__ that stores the code with double-underscore prefix
# FIXME: Implement reveal(self) that returns the stored code
