"""
Exercise 33: Abstract Properties

Create an abstract class with an abstract property, and a concrete class
that implements it.

Requirements:
    - Named(ABC) abstract class with an abstract property `name`
    - User(Named) with __init__(self, name) that stores name in _name
    - User implements the `name` property backed by the _name attribute

Example:
    >>> u = User("Alice")
    >>> u.name
    'Alice'
    >>> Named()  # raises TypeError
"""

from abc import ABC, abstractmethod


# TODO: Define abstract class Named(ABC) with abstract property `name`
# TODO: Define User(Named) implementing the name property
# FIXME: User.__init__ should store name in _name
# FIXME: User.name property getter should return _name
