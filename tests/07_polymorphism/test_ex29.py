"""Tests for Exercise 29: isinstance() Checks"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "07_polymorphism"))
from ex29_isinstance_check import Animal, Dog, Cat, classify


class TestIsinstanceCheck(unittest.TestCase):
    """Tests for the classify() function using isinstance()."""

    def test_classify_dog(self):
        """classify(Dog()) should return 'dog'."""
        self.assertEqual(
            classify(Dog()), "dog",
            "classify(Dog()) should return 'dog'"
        )

    def test_classify_cat(self):
        """classify(Cat()) should return 'cat'."""
        self.assertEqual(
            classify(Cat()), "cat",
            "classify(Cat()) should return 'cat'"
        )

    def test_classify_animal(self):
        """classify(Animal()) should return 'animal'."""
        self.assertEqual(
            classify(Animal()), "animal",
            "classify(Animal()) should return 'animal' (not 'dog' or 'cat')"
        )

    def test_classify_unknown_string(self):
        """classify() with a non-Animal should return 'unknown'."""
        self.assertEqual(
            classify("hello"), "unknown",
            "classify('hello') should return 'unknown'"
        )

    def test_classify_unknown_number(self):
        """classify() with a number should return 'unknown'."""
        self.assertEqual(
            classify(42), "unknown",
            "classify(42) should return 'unknown'"
        )

    def test_dog_is_instance_of_animal(self):
        """Dog is an Animal, but classify should return 'dog' not 'animal'."""
        d = Dog()
        self.assertIsInstance(d, Animal, "Dog should be an instance of Animal")
        self.assertEqual(
            classify(d), "dog",
            "classify must check Dog before Animal to return 'dog' (not 'animal')"
        )


if __name__ == "__main__":
    unittest.main()
