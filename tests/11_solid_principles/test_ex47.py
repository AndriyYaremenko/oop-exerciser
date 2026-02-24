"""Tests for Exercise 47: Dependency Inversion Principle"""
import sys
import os
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex47_dependency_inversion import DataStore, MemoryStore, AppService


class TestDataStore(unittest.TestCase):
    """Tests for the abstract DataStore class."""

    def test_is_abstract(self):
        """DataStore should be an abstract base class."""
        self.assertTrue(
            issubclass(DataStore, ABC),
            "DataStore should inherit from ABC"
        )

    def test_cannot_instantiate(self):
        """DataStore should not be directly instantiable."""
        with self.assertRaises(TypeError,
                               msg="Instantiating an abstract class should raise TypeError"):
            DataStore()


class TestMemoryStore(unittest.TestCase):
    """Tests for the MemoryStore implementation."""

    def test_save_and_get(self):
        """save() then get() should return the saved value."""
        store = MemoryStore()
        store.save("key1", "value1")
        self.assertEqual(
            store.get("key1"), "value1",
            "get() should return the value that was saved"
        )

    def test_get_missing_key(self):
        """get() with a missing key should return None."""
        store = MemoryStore()
        self.assertIsNone(
            store.get("missing"),
            "get() should return None for keys that have not been saved"
        )

    def test_overwrite_value(self):
        """Saving the same key again should overwrite the previous value."""
        store = MemoryStore()
        store.save("k", "old")
        store.save("k", "new")
        self.assertEqual(
            store.get("k"), "new",
            "Saving the same key twice should overwrite the value"
        )

    def test_is_subclass_of_datastore(self):
        """MemoryStore should inherit from DataStore."""
        self.assertTrue(
            issubclass(MemoryStore, DataStore),
            "MemoryStore should be a subclass of DataStore"
        )


class TestAppService(unittest.TestCase):
    """Tests for the AppService class."""

    def test_set_and_get_config(self):
        """set_config/get_config should delegate to the store."""
        svc = AppService(MemoryStore())
        svc.set_config("theme", "dark")
        self.assertEqual(
            svc.get_config("theme"), "dark",
            "get_config() should return the value set via set_config()"
        )

    def test_get_missing_config(self):
        """get_config() for a missing key should return None."""
        svc = AppService(MemoryStore())
        self.assertIsNone(
            svc.get_config("nonexistent"),
            "get_config() should return None for missing keys"
        )

    def test_multiple_configs(self):
        """Multiple config values should coexist."""
        svc = AppService(MemoryStore())
        svc.set_config("a", "1")
        svc.set_config("b", "2")
        self.assertEqual(svc.get_config("a"), "1", "Config 'a' should persist")
        self.assertEqual(svc.get_config("b"), "2", "Config 'b' should persist")

    def test_uses_injected_store(self):
        """AppService should use the store passed to it, not create its own."""
        store = MemoryStore()
        svc = AppService(store)
        svc.set_config("x", "y")
        self.assertEqual(
            store.get("x"), "y",
            "AppService should delegate to the injected store instance"
        )


if __name__ == "__main__":
    unittest.main()
