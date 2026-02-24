"""
Exercise 16: Class Methods and Shared State
=============================================

A `@classmethod` receives the class (`cls`) as its first argument, which
makes it ideal for methods that operate on class-level data.

Your task:
    Define a class called `Registry` with:
    - A class variable `items` initialized to an empty list `[]`.
    - A `@classmethod` called `register(cls, item)` that appends `item`
      to `cls.items`.
    - A `@classmethod` called `get_all(cls)` that returns `cls.items`.

Example:
    >>> Registry.register("alpha")
    >>> Registry.register("beta")
    >>> Registry.get_all()
    ['alpha', 'beta']
"""

# TODO: Define a class Registry with class variable items = [].
# TODO: Add @classmethod register(cls, item) that appends to cls.items.
# TODO: Add @classmethod get_all(cls) that returns cls.items.
