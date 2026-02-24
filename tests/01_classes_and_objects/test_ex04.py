"""Tests for Exercise 04: Class Docstring."""

import unittest
import inspect

from ex04_class_docstring import Robot


class TestClassDocstring(unittest.TestCase):
    """Tests that verify Robot class has the correct docstring."""

    def test_robot_is_a_class(self):
        """Robot should be defined as a class."""
        self.assertTrue(
            inspect.isclass(Robot),
            "Robot should be a class defined with the `class` keyword.",
        )

    def test_robot_has_docstring(self):
        """Robot should have a non-empty docstring."""
        self.assertIsNotNone(
            Robot.__doc__,
            "Robot should have a docstring. Place a string as the first "
            "line inside the class body.",
        )

    def test_robot_docstring_content(self):
        """Robot's docstring should contain the expected text."""
        self.assertIn(
            "A robot that can perform tasks.",
            Robot.__doc__,
            'Robot\'s docstring should contain "A robot that can perform tasks." '
            "Make sure you typed it exactly.",
        )

    def test_robot_can_be_instantiated(self):
        """Robot should be instantiable with no arguments."""
        try:
            robot = Robot()
        except TypeError as e:
            self.fail(
                f"Robot() raised TypeError: {e}. "
                "A docstring alone should not prevent instantiation."
            )
        self.assertIsInstance(robot, Robot)


if __name__ == "__main__":
    unittest.main()
