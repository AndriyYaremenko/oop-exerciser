"""Tests for Exercise 28: Duck Typing"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "07_polymorphism"))
from ex28_duck_typing import File, Database, read_data


class TestDuckTyping(unittest.TestCase):
    """Tests for duck typing with File, Database, and read_data()."""

    def test_file_read(self):
        """File.read() should return 'file data'."""
        self.assertEqual(
            File().read(), "file data",
            "File.read() should return 'file data'"
        )

    def test_database_read(self):
        """Database.read() should return 'db data'."""
        self.assertEqual(
            Database().read(), "db data",
            "Database.read() should return 'db data'"
        )

    def test_read_data_with_file(self):
        """read_data() should work with a File object."""
        self.assertEqual(
            read_data(File()), "file data",
            "read_data(File()) should return 'file data'"
        )

    def test_read_data_with_database(self):
        """read_data() should work with a Database object."""
        self.assertEqual(
            read_data(Database()), "db data",
            "read_data(Database()) should return 'db data'"
        )

    def test_read_data_with_custom_object(self):
        """read_data() should work with any object that has a read() method."""
        class CustomSource:
            def read(self):
                return "custom data"
        self.assertEqual(
            read_data(CustomSource()), "custom data",
            "read_data() should work with any object that has a read() method (duck typing)"
        )

    def test_file_and_database_are_unrelated(self):
        """File and Database should not share a common base class (besides object)."""
        file_bases = set(File.__mro__) - {File, object}
        db_bases = set(Database.__mro__) - {Database, object}
        self.assertEqual(
            file_bases & db_bases, set(),
            "File and Database should be unrelated classes (duck typing, not inheritance)"
        )


if __name__ == "__main__":
    unittest.main()
