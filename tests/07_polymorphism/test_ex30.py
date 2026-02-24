"""Tests for Exercise 30: Polymorphic Collection"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "07_polymorphism"))
from ex30_polymorphic_collection import (
    TextFormatter, UpperFormatter, TitleFormatter, format_all
)


class TestPolymorphicCollection(unittest.TestCase):
    """Tests for TextFormatter hierarchy and format_all()."""

    def test_text_formatter_identity(self):
        """TextFormatter.format() should return text unchanged."""
        self.assertEqual(
            TextFormatter().format("hello world"), "hello world",
            "TextFormatter.format() should return the text unchanged"
        )

    def test_upper_formatter(self):
        """UpperFormatter.format() should return text in uppercase."""
        self.assertEqual(
            UpperFormatter().format("hello world"), "HELLO WORLD",
            "UpperFormatter.format() should return text.upper()"
        )

    def test_title_formatter(self):
        """TitleFormatter.format() should return text in title case."""
        self.assertEqual(
            TitleFormatter().format("hello world"), "Hello World",
            "TitleFormatter.format() should return text.title()"
        )

    def test_format_all_all_three(self):
        """format_all() should apply each formatter and return a list."""
        formatters = [TextFormatter(), UpperFormatter(), TitleFormatter()]
        self.assertEqual(
            format_all(formatters, "hello world"),
            ["hello world", "HELLO WORLD", "Hello World"],
            "format_all() should return a list of each formatter's result"
        )

    def test_format_all_empty(self):
        """format_all() with empty formatters list should return empty list."""
        self.assertEqual(
            format_all([], "hello"), [],
            "format_all([], text) should return an empty list"
        )

    def test_upper_formatter_is_text_formatter(self):
        """UpperFormatter should be a subclass of TextFormatter."""
        self.assertTrue(
            issubclass(UpperFormatter, TextFormatter),
            "UpperFormatter should inherit from TextFormatter"
        )

    def test_title_formatter_is_text_formatter(self):
        """TitleFormatter should be a subclass of TextFormatter."""
        self.assertTrue(
            issubclass(TitleFormatter, TextFormatter),
            "TitleFormatter should inherit from TextFormatter"
        )


if __name__ == "__main__":
    unittest.main()
