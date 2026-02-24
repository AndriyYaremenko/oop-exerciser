"""Tests for Exercise 05: Instance Attributes."""

import unittest
import inspect

from ex05_instance_attributes import Person, alice


class TestInstanceAttributes(unittest.TestCase):
    """Tests that verify Person class and alice's attributes."""

    def test_person_is_a_class(self):
        """Person should be defined as a class."""
        self.assertTrue(
            inspect.isclass(Person),
            "Person should be a class defined with the `class` keyword.",
        )

    def test_alice_is_instance_of_person(self):
        """alice should be an instance of Person."""
        self.assertIsInstance(
            alice,
            Person,
            "alice should be an instance of Person. Use `Person()` to create it.",
        )

    def test_alice_has_name_attribute(self):
        """alice should have a `name` attribute."""
        self.assertTrue(
            hasattr(alice, "name"),
            "alice should have a `name` attribute. Set it with `alice.name = ...`.",
        )

    def test_alice_name_is_correct(self):
        """alice.name should be 'Alice'."""
        self.assertEqual(
            alice.name,
            "Alice",
            'alice.name should be "Alice". Check your spelling and capitalization.',
        )

    def test_alice_has_age_attribute(self):
        """alice should have an `age` attribute."""
        self.assertTrue(
            hasattr(alice, "age"),
            "alice should have an `age` attribute. Set it with `alice.age = ...`.",
        )

    def test_alice_age_is_correct(self):
        """alice.age should be 30."""
        self.assertEqual(
            alice.age,
            30,
            "alice.age should be 30 (an integer, not a string).",
        )


if __name__ == "__main__":
    unittest.main()
