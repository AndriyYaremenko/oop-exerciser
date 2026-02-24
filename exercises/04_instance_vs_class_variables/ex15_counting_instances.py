"""
Exercise 15: Counting Instances with a Class Variable
=======================================================

A common pattern is to use a class variable as a counter that increments
every time a new instance is created.

Your task:
    Define a class called `Tracker` with:
    - A class variable `count` initialized to 0.
    - An `__init__` method that increments `Tracker.count` by 1 each time
      a new instance is created.

Important: Increment the *class* variable (`Tracker.count`), not an
instance variable.

Example:
    >>> Tracker.count
    0
    >>> a = Tracker()
    >>> Tracker.count
    1
    >>> b = Tracker()
    >>> Tracker.count
    2
"""

# TODO: Define a class Tracker with class variable count = 0.
# TODO: In __init__, increment Tracker.count by 1.
