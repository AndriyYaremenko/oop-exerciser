"""Tests for Exercise 20: Properties (Getter and Setter)"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "05_encapsulation"))
from ex20_properties import Temperature


class TestTemperature(unittest.TestCase):
    """Tests for the Temperature class with fahrenheit property."""

    def test_default_celsius(self):
        """Default Celsius should be 0.0."""
        t = Temperature()
        self.assertAlmostEqual(
            t.celsius, 0.0,
            msg="Default celsius should be 0.0 when no argument is given"
        )

    def test_initial_celsius(self):
        """Celsius should be set from __init__."""
        t = Temperature(100)
        self.assertAlmostEqual(
            t.celsius, 100,
            msg="celsius should store the value passed to __init__"
        )

    def test_fahrenheit_getter_boiling(self):
        """100 Celsius should equal 212 Fahrenheit."""
        t = Temperature(100)
        self.assertAlmostEqual(
            t.fahrenheit, 212.0,
            msg="100 Celsius should convert to 212 Fahrenheit (C * 9/5 + 32)"
        )

    def test_fahrenheit_getter_freezing(self):
        """0 Celsius should equal 32 Fahrenheit."""
        t = Temperature(0)
        self.assertAlmostEqual(
            t.fahrenheit, 32.0,
            msg="0 Celsius should convert to 32 Fahrenheit"
        )

    def test_fahrenheit_setter(self):
        """Setting fahrenheit to 32 should set celsius to 0."""
        t = Temperature()
        t.fahrenheit = 32
        self.assertAlmostEqual(
            t.celsius, 0.0,
            msg="Setting fahrenheit to 32 should convert celsius to 0.0"
        )

    def test_fahrenheit_setter_boiling(self):
        """Setting fahrenheit to 212 should set celsius to 100."""
        t = Temperature()
        t.fahrenheit = 212
        self.assertAlmostEqual(
            t.celsius, 100.0,
            msg="Setting fahrenheit to 212 should convert celsius to 100.0"
        )

    def test_round_trip_conversion(self):
        """Setting fahrenheit and reading it back should be consistent."""
        t = Temperature()
        t.fahrenheit = 98.6
        self.assertAlmostEqual(
            t.fahrenheit, 98.6, places=1,
            msg="Setting and getting fahrenheit should round-trip correctly"
        )


if __name__ == "__main__":
    unittest.main()
