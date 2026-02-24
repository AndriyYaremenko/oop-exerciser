"""
Exercise 47: Dependency Inversion Principle (DIP)

High-level modules should not depend on low-level modules. Both should depend
on abstractions.

Requirements:
    - Create an abstract class `DataStore` (ABC) with:
        - abstract method save(self, key, value)
        - abstract method get(self, key)
    - Create `MemoryStore(DataStore)` that stores data in an internal dict:
        - __init__(self) initialises an empty dict (self._data)
        - save(self, key, value) stores value under key
        - get(self, key) returns the value, or None if not found
    - Create `AppService` with:
        - __init__(self, store: DataStore) storing the data store
        - set_config(self, key, value) delegating to store.save
        - get_config(self, key) delegating to store.get

Example:
    >>> store = MemoryStore()
    >>> service = AppService(store)
    >>> service.set_config("theme", "dark")
    >>> service.get_config("theme")
    'dark'
"""

from abc import ABC, abstractmethod


# TODO: Define the abstract DataStore class
# FIXME: Declare abstract methods save(self, key, value) and get(self, key)


# TODO: Define MemoryStore(DataStore) backed by a dict
# FIXME: Implement __init__, save, and get


# TODO: Define AppService that depends on the DataStore abstraction
# FIXME: Implement __init__, set_config, and get_config
