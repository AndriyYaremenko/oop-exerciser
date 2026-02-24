"""Tests for Exercise 14: Instance vs Class Variable Shadowing."""

import unittest

from ex14_instance_vs_class import Flower, rose


class TestInstanceVsClass(unittest.TestCase):
    """Tests that verify instance attribute shadows class variable."""

    def test_flower_class_color(self):
        """Flower.color should still be 'red' (the class variable)."""
        self.assertEqual(
            Flower.color,
            "red",
            "Flower.color should remain 'red'. Setting rose.color should "
            "not change the class variable.",
        )

    def test_rose_is_instance(self):
        """rose should be an instance of Flower."""
        self.assertIsInstance(
            rose,
            Flower,
            "rose should be an instance of Flower.",
        )

    def test_rose_color_is_white(self):
        """rose.color should be 'white' (the instance variable)."""
        self.assertEqual(
            rose.color,
            "white",
            'rose.color should be "white". Set it with `rose.color = "white"`.',
        )

    def test_new_instance_gets_class_color(self):
        """A new Flower instance should still see color='red'."""
        daisy = Flower()
        self.assertEqual(
            daisy.color,
            "red",
            "A new Flower() instance should see the class variable color='red', "
            "not rose's overridden value.",
        )

    def test_class_variable_unchanged(self):
        """The class variable should be unaffected by instance assignment."""
        self.assertIn(
            "color",
            Flower.__dict__,
            "Flower should have 'color' as a class-level variable.",
        )
        self.assertEqual(Flower.__dict__["color"], "red")


if __name__ == "__main__":
    unittest.main()
