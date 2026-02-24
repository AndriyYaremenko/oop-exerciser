"""Tests for Exercise 01: Define Your First Class."""

import unittest
import inspect

from ex01_first_class import Dog


class TestFirstClass(unittest.TestCase):
    """Tests that verify the Dog class is correctly defined."""

    def test_dog_is_a_class(self):
        """Dog should be a class, not a function or variable."""
        self.assertTrue(
            inspect.isclass(Dog),
            "Dog should be a class. Make sure you used the `class` keyword.",
        )

    def test_dog_can_be_instantiated(self):
        """It should be possible to create an instance of Dog with no arguments."""
        try:
            dog = Dog()
        except TypeError as e:
            self.fail(
                f"Dog() raised TypeError: {e}. "
                "Make sure Dog can be created without any arguments."
            )
        self.assertIsInstance(
            dog,
            Dog,
            "The object created by Dog() should be an instance of Dog.",
        )

    def test_two_dogs_are_different_objects(self):
        """Each call to Dog() should produce a distinct object."""
        dog1 = Dog()
        dog2 = Dog()
        self.assertIsNot(
            dog1,
            dog2,
            "Two separate calls to Dog() should create two different objects.",
        )


if __name__ == "__main__":
    unittest.main()
