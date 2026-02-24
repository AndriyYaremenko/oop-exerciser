"""Tests for Exercise 33: Abstract Properties"""
import sys
import os
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "08_abstraction"))
from ex33_abstract_property import Named, User


class TestAbstractProperty(unittest.TestCase):
    """Tests for Named abstract property and User implementation."""

    def test_named_cannot_be_instantiated(self):
        """Named should not be instantiable because it has an abstract property."""
        with self.assertRaises(
            TypeError,
            msg="Named() should raise TypeError (abstract property not implemented)"
        ):
            Named()

    def test_named_is_abstract(self):
        """Named should inherit from ABC."""
        self.assertTrue(
            issubclass(Named, ABC),
            "Named should inherit from ABC"
        )

    def test_user_name_property(self):
        """User.name should return the name set in __init__."""
        u = User("Alice")
        self.assertEqual(
            u.name, "Alice",
            "User('Alice').name should return 'Alice'"
        )

    def test_user_stores_in_underscore_name(self):
        """User should store the name in _name attribute."""
        u = User("Bob")
        self.assertEqual(
            u._name, "Bob",
            "User should store the name in the _name attribute"
        )

    def test_user_is_named(self):
        """User should be a subclass of Named."""
        self.assertTrue(
            issubclass(User, Named),
            "User should inherit from Named"
        )

    def test_name_is_property(self):
        """name should be implemented as a property on User."""
        self.assertIsInstance(
            type(User).name, property,
            "User.name should be a property (not a plain attribute)"
        )


if __name__ == "__main__":
    unittest.main()
