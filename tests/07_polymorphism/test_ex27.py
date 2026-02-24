"""Tests for Exercise 27: Polymorphism via Method Overriding"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "07_polymorphism"))
from ex27_method_overriding_poly import Dog, Cat, Duck, animal_sounds


class TestPolymorphicSpeaking(unittest.TestCase):
    """Tests for polymorphic speak() methods and animal_sounds()."""

    def test_dog_speak(self):
        """Dog.speak() should return 'Woof!'."""
        self.assertEqual(
            Dog().speak(), "Woof!",
            "Dog.speak() should return 'Woof!'"
        )

    def test_cat_speak(self):
        """Cat.speak() should return 'Meow!'."""
        self.assertEqual(
            Cat().speak(), "Meow!",
            "Cat.speak() should return 'Meow!'"
        )

    def test_duck_speak(self):
        """Duck.speak() should return 'Quack!'."""
        self.assertEqual(
            Duck().speak(), "Quack!",
            "Duck.speak() should return 'Quack!'"
        )

    def test_animal_sounds_all_three(self):
        """animal_sounds() should collect speak() results from all animals."""
        animals = [Dog(), Cat(), Duck()]
        self.assertEqual(
            animal_sounds(animals), ["Woof!", "Meow!", "Quack!"],
            "animal_sounds([Dog(), Cat(), Duck()]) should return ['Woof!', 'Meow!', 'Quack!']"
        )

    def test_animal_sounds_empty_list(self):
        """animal_sounds() with empty list should return empty list."""
        self.assertEqual(
            animal_sounds([]), [],
            "animal_sounds([]) should return an empty list"
        )

    def test_animal_sounds_single_animal(self):
        """animal_sounds() with a single animal should return a single-element list."""
        self.assertEqual(
            animal_sounds([Cat()]), ["Meow!"],
            "animal_sounds([Cat()]) should return ['Meow!']"
        )

    def test_animal_sounds_duplicates(self):
        """animal_sounds() should handle duplicate animal types."""
        self.assertEqual(
            animal_sounds([Dog(), Dog()]), ["Woof!", "Woof!"],
            "animal_sounds([Dog(), Dog()]) should return ['Woof!', 'Woof!']"
        )


if __name__ == "__main__":
    unittest.main()
