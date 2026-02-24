"""Tests for Exercise 34: Interface Pattern"""
import sys
import os
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "08_abstraction"))
from ex34_interface_pattern import Serializable, Deserializable, Config


class TestSerializableInterface(unittest.TestCase):
    """Tests for the Serializable abstract class."""

    def test_serializable_cannot_be_instantiated(self):
        """Serializable should not be directly instantiable."""
        with self.assertRaises(
            TypeError,
            msg="Serializable() should raise TypeError (abstract method)"
        ):
            Serializable()

    def test_serializable_is_abstract(self):
        """Serializable should inherit from ABC."""
        self.assertTrue(
            issubclass(Serializable, ABC),
            "Serializable should inherit from ABC"
        )


class TestDeserializableInterface(unittest.TestCase):
    """Tests for the Deserializable abstract class."""

    def test_deserializable_cannot_be_instantiated(self):
        """Deserializable should not be directly instantiable."""
        with self.assertRaises(
            TypeError,
            msg="Deserializable() should raise TypeError (abstract classmethod)"
        ):
            Deserializable()

    def test_deserializable_is_abstract(self):
        """Deserializable should inherit from ABC."""
        self.assertTrue(
            issubclass(Deserializable, ABC),
            "Deserializable should inherit from ABC"
        )


class TestConfig(unittest.TestCase):
    """Tests for the Config concrete class implementing both interfaces."""

    def test_config_stores_key(self):
        """Config should store the key attribute."""
        c = Config("host", "localhost")
        self.assertEqual(
            c.key, "host",
            "Config.key should store the key passed to __init__"
        )

    def test_config_stores_value(self):
        """Config should store the value attribute."""
        c = Config("host", "localhost")
        self.assertEqual(
            c.value, "localhost",
            "Config.value should store the value passed to __init__"
        )

    def test_serialize(self):
        """serialize() should return 'key=value'."""
        c = Config("host", "localhost")
        self.assertEqual(
            c.serialize(), "host=localhost",
            "Config('host', 'localhost').serialize() should return 'host=localhost'"
        )

    def test_deserialize(self):
        """deserialize() should parse 'key=value' and return a Config."""
        c = Config.deserialize("port=8080")
        self.assertEqual(
            c.key, "port",
            "Config.deserialize('port=8080').key should be 'port'"
        )
        self.assertEqual(
            c.value, "8080",
            "Config.deserialize('port=8080').value should be '8080'"
        )

    def test_deserialize_returns_config_instance(self):
        """deserialize() should return a Config instance."""
        c = Config.deserialize("key=val")
        self.assertIsInstance(
            c, Config,
            "Config.deserialize() should return a Config instance"
        )

    def test_round_trip(self):
        """Serializing and deserializing should produce equivalent Config."""
        original = Config("debug", "true")
        serialized = original.serialize()
        restored = Config.deserialize(serialized)
        self.assertEqual(
            restored.key, original.key,
            "Round-trip: deserialized key should match original key"
        )
        self.assertEqual(
            restored.value, original.value,
            "Round-trip: deserialized value should match original value"
        )

    def test_config_is_serializable(self):
        """Config should be a subclass of Serializable."""
        self.assertTrue(
            issubclass(Config, Serializable),
            "Config should inherit from Serializable"
        )

    def test_config_is_deserializable(self):
        """Config should be a subclass of Deserializable."""
        self.assertTrue(
            issubclass(Config, Deserializable),
            "Config should inherit from Deserializable"
        )


if __name__ == "__main__":
    unittest.main()
