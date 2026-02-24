"""Tests for Exercise 35: Basic Composition"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex35_composition_basic import Engine, Car


class TestEngine(unittest.TestCase):
    """Tests for the Engine class."""

    def test_horsepower_stored(self):
        """Engine should store the horsepower attribute."""
        engine = Engine(150)
        self.assertEqual(
            engine.horsepower, 150,
            "Engine.horsepower should store the value passed to __init__"
        )

    def test_start_returns_formatted_string(self):
        """Engine.start() should return 'Engine started ({hp}hp)'."""
        engine = Engine(200)
        self.assertEqual(
            engine.start(), "Engine started (200hp)",
            "start() should return 'Engine started ({horsepower}hp)'"
        )

    def test_start_different_horsepower(self):
        """Engine.start() should reflect the actual horsepower value."""
        engine = Engine(95)
        self.assertEqual(
            engine.start(), "Engine started (95hp)",
            "start() should use the horsepower value stored in the instance"
        )


class TestCar(unittest.TestCase):
    """Tests for the Car class using composition."""

    def test_brand_stored(self):
        """Car should store the brand attribute."""
        car = Car("Toyota", Engine(150))
        self.assertEqual(
            car.brand, "Toyota",
            "Car.brand should store the value passed to __init__"
        )

    def test_engine_stored(self):
        """Car should store the engine instance."""
        engine = Engine(150)
        car = Car("Toyota", engine)
        self.assertIs(
            car.engine, engine,
            "Car.engine should be the exact Engine instance passed to __init__"
        )

    def test_start_delegates_to_engine(self):
        """Car.start() should delegate to Engine.start() and prepend the brand."""
        engine = Engine(150)
        car = Car("Toyota", engine)
        self.assertEqual(
            car.start(), "Toyota: Engine started (150hp)",
            "Car.start() should return '{brand}: {engine.start()}'"
        )

    def test_start_different_values(self):
        """Car.start() should work with any brand and engine combination."""
        car = Car("BMW", Engine(300))
        self.assertEqual(
            car.start(), "BMW: Engine started (300hp)",
            "Car.start() should correctly combine brand and engine output"
        )

    def test_car_does_not_inherit_engine(self):
        """Car should use composition, not inheritance."""
        self.assertFalse(
            issubclass(Car, Engine),
            "Car should NOT inherit from Engine — use composition instead"
        )


if __name__ == "__main__":
    unittest.main()
