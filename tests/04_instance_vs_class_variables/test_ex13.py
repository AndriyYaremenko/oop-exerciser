"""Tests for Exercise 13: Class Variables."""

import unittest

from ex13_class_variable import Config


class TestClassVariable(unittest.TestCase):
    """Tests that verify Config.app_name is a shared class variable."""

    def test_class_has_app_name(self):
        """Config.app_name should be accessible on the class itself."""
        self.assertTrue(
            hasattr(Config, "app_name"),
            "Config should have a class variable called `app_name`. "
            "Define it directly inside the class body.",
        )

    def test_class_app_name_value(self):
        """Config.app_name should be 'MyApp'."""
        self.assertEqual(
            Config.app_name,
            "MyApp",
            'Config.app_name should be "MyApp". Check spelling.',
        )

    def test_instance_inherits_app_name(self):
        """Instances should also see the class variable."""
        c = Config()
        self.assertEqual(
            c.app_name,
            "MyApp",
            "An instance of Config should be able to access app_name.",
        )

    def test_two_instances_share_class_variable(self):
        """Two instances should see the same class variable value."""
        c1 = Config()
        c2 = Config()
        self.assertEqual(
            c1.app_name,
            c2.app_name,
            "Both instances should share the same app_name class variable.",
        )

    def test_app_name_is_class_level(self):
        """app_name should exist in the class __dict__, not just on instances."""
        self.assertIn(
            "app_name",
            Config.__dict__,
            "app_name should be defined at the class level (inside the class body, "
            "not inside __init__).",
        )


if __name__ == "__main__":
    unittest.main()
