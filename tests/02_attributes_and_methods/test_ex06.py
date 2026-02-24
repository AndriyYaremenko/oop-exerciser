"""Tests for Exercise 06: Methods."""

import unittest
import inspect

from ex06_methods import Greeter


class TestMethods(unittest.TestCase):
    """Tests that verify Greeter class and its greet method."""

    def test_greeter_is_a_class(self):
        """Greeter should be defined as a class."""
        self.assertTrue(
            inspect.isclass(Greeter),
            "Greeter should be a class defined with the `class` keyword.",
        )

    def test_greeter_has_greet_method(self):
        """Greeter should have a method called greet."""
        self.assertTrue(
            hasattr(Greeter, "greet"),
            "Greeter should have a method called `greet`. "
            "Define it inside the class with `def greet(self):`.",
        )

    def test_greet_is_callable(self):
        """greet should be a callable method."""
        g = Greeter()
        self.assertTrue(
            callable(getattr(g, "greet", None)),
            "greet should be callable. Make sure it is defined as a function.",
        )

    def test_greet_returns_hello_world(self):
        """greet() should return 'Hello, World!'."""
        g = Greeter()
        result = g.greet()
        self.assertEqual(
            result,
            "Hello, World!",
            'greet() should return exactly "Hello, World!" '
            "(check spelling, capitalization, and punctuation).",
        )

    def test_greet_returns_not_prints(self):
        """greet() should return a value, not just print it."""
        g = Greeter()
        result = g.greet()
        self.assertIsNotNone(
            result,
            "greet() returned None. Make sure you use `return`, not `print`.",
        )


if __name__ == "__main__":
    unittest.main()
