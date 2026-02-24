"""Tests for Exercise 09: The __init__ Constructor."""

import unittest

from ex09_basic_init import Dog


class TestBasicInit(unittest.TestCase):
    """Tests that verify Dog stores name and breed via __init__."""

    def test_dog_name(self):
        """Dog('Rex', 'Labrador').name should be 'Rex'."""
        dog = Dog("Rex", "Labrador")
        self.assertEqual(
            dog.name,
            "Rex",
            "Dog('Rex', 'Labrador').name should be 'Rex'. "
            "Set self.name = name in __init__.",
        )

    def test_dog_breed(self):
        """Dog('Rex', 'Labrador').breed should be 'Labrador'."""
        dog = Dog("Rex", "Labrador")
        self.assertEqual(
            dog.breed,
            "Labrador",
            "Dog('Rex', 'Labrador').breed should be 'Labrador'. "
            "Set self.breed = breed in __init__.",
        )

    def test_different_dog(self):
        """Creating a different dog should store different values."""
        dog = Dog("Buddy", "Poodle")
        self.assertEqual(dog.name, "Buddy", "Dog name should match what was passed in.")
        self.assertEqual(dog.breed, "Poodle", "Dog breed should match what was passed in.")

    def test_each_instance_is_independent(self):
        """Two dogs should have their own separate attributes."""
        dog1 = Dog("Rex", "Labrador")
        dog2 = Dog("Max", "Beagle")
        self.assertEqual(dog1.name, "Rex")
        self.assertEqual(dog2.name, "Max")
        self.assertNotEqual(
            dog1.name,
            dog2.name,
            "Each Dog instance should store its own name independently.",
        )


if __name__ == "__main__":
    unittest.main()
