"""Tests for Exercise 23: Calling super().__init__"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "06_inheritance"))
from ex23_super_init import Vehicle, ElectricCar


class TestSuperInit(unittest.TestCase):
    """Tests for Vehicle and ElectricCar using super().__init__."""

    def test_vehicle_brand(self):
        """Vehicle should store brand."""
        v = Vehicle("Toyota", "Camry")
        self.assertEqual(
            v.brand, "Toyota",
            "Vehicle.brand should store the brand passed to __init__"
        )

    def test_vehicle_model(self):
        """Vehicle should store model."""
        v = Vehicle("Toyota", "Camry")
        self.assertEqual(
            v.model, "Camry",
            "Vehicle.model should store the model passed to __init__"
        )

    def test_electric_car_brand(self):
        """ElectricCar should inherit brand from Vehicle via super().__init__."""
        car = ElectricCar("Tesla", "Model 3", 75)
        self.assertEqual(
            car.brand, "Tesla",
            "ElectricCar.brand should be set via super().__init__"
        )

    def test_electric_car_model(self):
        """ElectricCar should inherit model from Vehicle via super().__init__."""
        car = ElectricCar("Tesla", "Model 3", 75)
        self.assertEqual(
            car.model, "Model 3",
            "ElectricCar.model should be set via super().__init__"
        )

    def test_electric_car_battery(self):
        """ElectricCar should store battery_kwh."""
        car = ElectricCar("Tesla", "Model 3", 75)
        self.assertEqual(
            car.battery_kwh, 75,
            "ElectricCar.battery_kwh should store the battery capacity"
        )

    def test_electric_car_is_vehicle(self):
        """ElectricCar should be an instance of Vehicle."""
        car = ElectricCar("Tesla", "Model 3", 75)
        self.assertIsInstance(
            car, Vehicle,
            "ElectricCar should be an instance of Vehicle"
        )


if __name__ == "__main__":
    unittest.main()
