"""Tests for Exercise 16: Class Methods and Shared State."""

import unittest

from ex16_class_methods import Registry


class TestClassMethods(unittest.TestCase):
    """Tests that verify Registry.register and Registry.get_all."""

    def setUp(self):
        """Clear the registry before each test to ensure independence."""
        Registry.items = []

    def test_initial_items_empty(self):
        """Registry.items should start as an empty list."""
        self.assertEqual(
            Registry.items,
            [],
            "Registry.items should be an empty list before any registrations.",
        )

    def test_register_adds_item(self):
        """register('alpha') should add 'alpha' to items."""
        Registry.register("alpha")
        self.assertIn(
            "alpha",
            Registry.items,
            "After Registry.register('alpha'), 'alpha' should be in Registry.items. "
            "Use cls.items.append(item).",
        )

    def test_register_multiple_items(self):
        """Registering multiple items should add all of them in order."""
        Registry.register("alpha")
        Registry.register("beta")
        Registry.register("gamma")
        self.assertEqual(
            Registry.items,
            ["alpha", "beta", "gamma"],
            "Items should be stored in the order they were registered.",
        )

    def test_get_all_returns_items(self):
        """get_all() should return the list of registered items."""
        Registry.register("x")
        Registry.register("y")
        result = Registry.get_all()
        self.assertEqual(
            result,
            ["x", "y"],
            "get_all() should return cls.items containing all registered items.",
        )

    def test_get_all_returns_empty_when_nothing_registered(self):
        """get_all() should return an empty list when nothing has been registered."""
        result = Registry.get_all()
        self.assertEqual(
            result,
            [],
            "get_all() should return an empty list if nothing was registered.",
        )

    def test_register_is_classmethod(self):
        """register should be a classmethod."""
        self.assertTrue(
            isinstance(Registry.__dict__["register"], classmethod),
            "register should be decorated with @classmethod.",
        )

    def test_get_all_is_classmethod(self):
        """get_all should be a classmethod."""
        self.assertTrue(
            isinstance(Registry.__dict__["get_all"], classmethod),
            "get_all should be decorated with @classmethod.",
        )


if __name__ == "__main__":
    unittest.main()
