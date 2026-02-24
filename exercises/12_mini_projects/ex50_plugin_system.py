"""
Exercise 50: Mini-Project — Plugin System

Build a plugin system where plugins register themselves in a central registry
and can be looked up by name.

Requirements:
    - Create an abstract class `Plugin` (ABC) with:
        - abstract property name (use @property + @abstractmethod)
        - abstract method execute(self, data)
    - Create `PluginRegistry` with:
        - __init__(self) initialising an empty dict (self._plugins)
        - register(self, plugin) storing plugin under plugin.name
        - get_plugin(self, name) returning the plugin, or None if not found
        - list_plugins() returning a sorted list of registered plugin names
    - Create `UpperPlugin(Plugin)` with:
        - name property returning "upper"
        - execute returning data.upper()
    - Create `ReversePlugin(Plugin)` with:
        - name property returning "reverse"
        - execute returning data[::-1]

Example:
    >>> registry = PluginRegistry()
    >>> registry.register(UpperPlugin())
    >>> registry.get_plugin("upper").execute("hello")
    'HELLO'
"""

from abc import ABC, abstractmethod


# TODO: Define the abstract Plugin class
# FIXME: Declare abstract property `name`
# FIXME: Declare abstract method execute(self, data)


# TODO: Define the PluginRegistry class
# FIXME: Implement __init__, register, get_plugin, list_plugins


# TODO: Define UpperPlugin(Plugin)
# FIXME: Implement name property and execute


# TODO: Define ReversePlugin(Plugin)
# FIXME: Implement name property and execute
