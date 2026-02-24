"""Tests for Exercise 22: Basic Inheritance"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "06_inheritance"))
from ex22_basic_inheritance import Animal, Dog, Cat


class TestBasicInheritance(unittest.TestCase):
    """Tests for Animal, Dog, and Cat basic inheritance."""

    def test_animal_speak(self):
        """Animal.speak() should return '...'."""
        a = Animal()
        self.assertEqual(
            a.speak(), "...",
            "Animal.speak() should return '...'"
        )

    def test_dog_inherits_speak(self):
        """Dog should inherit speak() from Animal, returning '...'."""
        d = Dog()
        self.assertEqual(
            d.speak(), "...",
            "Dog.speak() should return '...' (inherited from Animal)"
        )

    def test_cat_inherits_speak(self):
        """Cat should inherit speak() from Animal, returning '...'."""
        c = Cat()
        self.assertEqual(
            c.speak(), "...",
            "Cat.speak() should return '...' (inherited from Animal)"
        )

    def test_dog_is_instance_of_animal(self):
        """Dog should be an instance of Animal."""
        d = Dog()
        self.assertIsInstance(
            d, Animal,
            "Dog instances should be instances of Animal (inheritance)"
        )

    def test_cat_is_instance_of_animal(self):
        """Cat should be an instance of Animal."""
        c = Cat()
        self.assertIsInstance(
            c, Animal,
            "Cat instances should be instances of Animal (inheritance)"
        )

    def test_dog_is_subclass_of_animal(self):
        """Dog should be a subclass of Animal."""
        self.assertTrue(
            issubclass(Dog, Animal),
            "Dog should be a subclass of Animal"
        )

    def test_cat_is_subclass_of_animal(self):
        """Cat should be a subclass of Animal."""
        self.assertTrue(
            issubclass(Cat, Animal),
            "Cat should be a subclass of Animal"
        )


if __name__ == "__main__":
    unittest.main()
