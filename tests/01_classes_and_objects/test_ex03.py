"""Tests for Exercise 03: Multiple Instances."""

import unittest
import inspect

from ex03_multiple_instances import Cat, cat1, cat2, are_same


class TestMultipleInstances(unittest.TestCase):
    """Tests that verify Cat class, two instances, and identity check."""

    def test_cat_is_a_class(self):
        """Cat should be defined as a class."""
        self.assertTrue(
            inspect.isclass(Cat),
            "Cat should be a class defined with the `class` keyword.",
        )

    def test_cat1_is_instance_of_cat(self):
        """cat1 should be an instance of Cat."""
        self.assertIsInstance(
            cat1,
            Cat,
            "cat1 should be an instance of Cat. Use `Cat()` to create it.",
        )

    def test_cat2_is_instance_of_cat(self):
        """cat2 should be an instance of Cat."""
        self.assertIsInstance(
            cat2,
            Cat,
            "cat2 should be an instance of Cat. Use `Cat()` to create it.",
        )

    def test_cat1_and_cat2_are_different_objects(self):
        """cat1 and cat2 should be two separate objects."""
        self.assertIsNot(
            cat1,
            cat2,
            "cat1 and cat2 should be different objects. "
            "Create each one with a separate call to Cat().",
        )

    def test_are_same_is_false(self):
        """are_same should be False because cat1 and cat2 are different objects."""
        self.assertIs(
            are_same,
            False,
            "are_same should be False. Use `cat1 is cat2` to compare identity.",
        )

    def test_are_same_is_boolean(self):
        """are_same should be a boolean value."""
        self.assertIsInstance(
            are_same,
            bool,
            "are_same should be a bool. The `is` operator returns True or False.",
        )


if __name__ == "__main__":
    unittest.main()
