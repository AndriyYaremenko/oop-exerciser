"""
Exercise 34: Interface Pattern (Multiple Abstract Classes)

Create two abstract "interfaces" and a concrete class that implements both.

Requirements:
    - Serializable(ABC) with abstract method serialize(self) -> str
    - Deserializable(ABC) with abstract classmethod deserialize(cls, data: str)
    - Config(Serializable, Deserializable) with:
        - __init__(self, key, value) storing key and value as attributes
        - serialize() returns "key=value" (e.g., "host=localhost")
        - deserialize(data) class method that parses "key=value" string and
          returns a new Config instance

Example:
    >>> c = Config("host", "localhost")
    >>> c.serialize()
    'host=localhost'
    >>> c2 = Config.deserialize("port=8080")
    >>> c2.key
    'port'
    >>> c2.value
    '8080'
"""

from abc import ABC, abstractmethod


# TODO: Define Serializable(ABC) with abstract method serialize(self) -> str
# TODO: Define Deserializable(ABC) with abstract classmethod deserialize(cls, data: str)
# TODO: Define Config(Serializable, Deserializable) implementing both
# FIXME: Config.__init__ should store key and value
# FIXME: Config.serialize should return "key=value"
# FIXME: Config.deserialize should parse "key=value" and return a new Config
