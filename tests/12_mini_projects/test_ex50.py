"""Tests for Exercise 50: Mini-Project — Plugin System"""
import sys
import os
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex50_plugin_system import (
    Plugin, PluginRegistry, UpperPlugin, ReversePlugin
)


class TestPlugin(unittest.TestCase):
    """Tests for the abstract Plugin class."""

    def test_is_abstract(self):
        """Plugin should be an abstract base class."""
        self.assertTrue(
            issubclass(Plugin, ABC),
            "Plugin should inherit from ABC"
        )

    def test_cannot_instantiate(self):
        """Plugin should not be directly instantiable."""
        with self.assertRaises(TypeError,
                               msg="Instantiating an abstract class should raise TypeError"):
            Plugin()


class TestUpperPlugin(unittest.TestCase):
    """Tests for the UpperPlugin class."""

    def test_name(self):
        """UpperPlugin.name should return 'upper'."""
        p = UpperPlugin()
        self.assertEqual(
            p.name, "upper",
            "UpperPlugin.name should be 'upper'"
        )

    def test_execute(self):
        """UpperPlugin.execute() should uppercase the data."""
        p = UpperPlugin()
        self.assertEqual(
            p.execute("hello"), "HELLO",
            "UpperPlugin.execute('hello') should return 'HELLO'"
        )

    def test_is_plugin(self):
        """UpperPlugin should be a subclass of Plugin."""
        self.assertTrue(
            issubclass(UpperPlugin, Plugin),
            "UpperPlugin should inherit from Plugin"
        )


class TestReversePlugin(unittest.TestCase):
    """Tests for the ReversePlugin class."""

    def test_name(self):
        """ReversePlugin.name should return 'reverse'."""
        p = ReversePlugin()
        self.assertEqual(
            p.name, "reverse",
            "ReversePlugin.name should be 'reverse'"
        )

    def test_execute(self):
        """ReversePlugin.execute() should reverse the data."""
        p = ReversePlugin()
        self.assertEqual(
            p.execute("hello"), "olleh",
            "ReversePlugin.execute('hello') should return 'olleh'"
        )

    def test_is_plugin(self):
        """ReversePlugin should be a subclass of Plugin."""
        self.assertTrue(
            issubclass(ReversePlugin, Plugin),
            "ReversePlugin should inherit from Plugin"
        )


class TestPluginRegistry(unittest.TestCase):
    """Tests for the PluginRegistry class."""

    def test_register_and_get(self):
        """register() then get_plugin() should return the plugin."""
        reg = PluginRegistry()
        plugin = UpperPlugin()
        reg.register(plugin)
        self.assertIs(
            reg.get_plugin("upper"), plugin,
            "get_plugin('upper') should return the registered UpperPlugin"
        )

    def test_get_missing_plugin(self):
        """get_plugin() with an unknown name should return None."""
        reg = PluginRegistry()
        self.assertIsNone(
            reg.get_plugin("nonexistent"),
            "get_plugin() should return None for unregistered names"
        )

    def test_list_plugins_sorted(self):
        """list_plugins() should return plugin names sorted alphabetically."""
        reg = PluginRegistry()
        reg.register(ReversePlugin())
        reg.register(UpperPlugin())
        self.assertEqual(
            reg.list_plugins(), ["reverse", "upper"],
            "list_plugins() should return sorted plugin names"
        )

    def test_list_plugins_empty(self):
        """list_plugins() on a fresh registry should return an empty list."""
        reg = PluginRegistry()
        self.assertEqual(
            reg.list_plugins(), [],
            "list_plugins() should return [] when no plugins are registered"
        )

    def test_execute_via_registry(self):
        """A plugin retrieved from the registry should be fully functional."""
        reg = PluginRegistry()
        reg.register(UpperPlugin())
        result = reg.get_plugin("upper").execute("test")
        self.assertEqual(
            result, "TEST",
            "Plugins retrieved from the registry should work correctly"
        )


if __name__ == "__main__":
    unittest.main()
