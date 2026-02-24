"""Tests for Exercise 02: Create an Instance."""

import unittest
import inspect

from ex02_create_instance import Car, my_car


class TestCreateInstance(unittest.TestCase):
    """Tests that verify Car class and my_car instance."""

    def test_car_is_a_class(self):
        """Car should be defined as a class."""
        self.assertTrue(
            inspect.isclass(Car),
            "Car should be a class. Did you use the `class` keyword?",
        )

    def test_my_car_exists(self):
        """my_car should not be None."""
        self.assertIsNotNone(
            my_car,
            "my_car should not be None. Assign it an instance of Car.",
        )

    def test_my_car_is_instance_of_car(self):
        """my_car should be an instance of the Car class."""
        self.assertIsInstance(
            my_car,
            Car,
            "my_car should be an instance of Car. Use `Car()` to create it.",
        )


if __name__ == "__main__":
    unittest.main()
