"""Tests for Exercise 17: Public Attributes"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "05_encapsulation"))
from ex17_public_attributes import Product


class TestProduct(unittest.TestCase):
    """Tests for the Product class with public attributes."""

    def test_name_attribute_stored(self):
        """Product should store the name as a public attribute."""
        p = Product("Widget", 9.99)
        self.assertEqual(
            p.name, "Widget",
            "Product.name should store the name passed to __init__"
        )

    def test_price_attribute_stored(self):
        """Product should store the price as a public attribute."""
        p = Product("Widget", 9.99)
        self.assertEqual(
            p.price, 9.99,
            "Product.price should store the price passed to __init__"
        )

    def test_display_format(self):
        """display() should return a properly formatted string."""
        p = Product("Widget", 9.99)
        self.assertEqual(
            p.display(), "Product: Widget, Price: $9.99",
            "display() should return 'Product: {name}, Price: ${price:.2f}'"
        )

    def test_display_format_whole_number(self):
        """display() should format whole-number prices with two decimal places."""
        p = Product("Gadget", 25)
        self.assertEqual(
            p.display(), "Product: Gadget, Price: $25.00",
            "display() should always show two decimal places for the price"
        )

    def test_attributes_are_modifiable(self):
        """Public attributes should be freely modifiable from outside the class."""
        p = Product("Widget", 9.99)
        p.name = "Gizmo"
        p.price = 19.99
        self.assertEqual(p.name, "Gizmo", "Public attributes should be modifiable")
        self.assertEqual(p.price, 19.99, "Public attributes should be modifiable")

    def test_display_reflects_modified_attributes(self):
        """display() should reflect changes made to public attributes."""
        p = Product("Widget", 9.99)
        p.name = "Gizmo"
        p.price = 19.99
        self.assertEqual(
            p.display(), "Product: Gizmo, Price: $19.99",
            "display() should use the current attribute values"
        )


if __name__ == "__main__":
    unittest.main()
