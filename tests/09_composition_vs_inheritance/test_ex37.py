"""Tests for Exercise 37: Has-A vs Is-A Relationships"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex37_has_a_vs_is_a import Address, Employee


class TestAddress(unittest.TestCase):
    """Tests for the Address class."""

    def test_street_stored(self):
        """Address should store the street attribute."""
        addr = Address("123 Main St", "Springfield")
        self.assertEqual(
            addr.street, "123 Main St",
            "Address.street should store the value passed to __init__"
        )

    def test_city_stored(self):
        """Address should store the city attribute."""
        addr = Address("123 Main St", "Springfield")
        self.assertEqual(
            addr.city, "Springfield",
            "Address.city should store the value passed to __init__"
        )


class TestEmployee(unittest.TestCase):
    """Tests for the Employee class using composition."""

    def test_name_stored(self):
        """Employee should store the name attribute."""
        emp = Employee("Alice", Address("1 St", "NY"))
        self.assertEqual(
            emp.name, "Alice",
            "Employee.name should store the value passed to __init__"
        )

    def test_address_stored(self):
        """Employee should store the address instance."""
        addr = Address("1 St", "NY")
        emp = Employee("Alice", addr)
        self.assertIs(
            emp.address, addr,
            "Employee.address should be the exact Address instance passed in"
        )

    def test_full_info_format(self):
        """full_info() should return '{name}, {street}, {city}'."""
        addr = Address("123 Main St", "Springfield")
        emp = Employee("Alice", addr)
        self.assertEqual(
            emp.full_info(), "Alice, 123 Main St, Springfield",
            "full_info() should return '{name}, {address.street}, {address.city}'"
        )

    def test_full_info_different_values(self):
        """full_info() should work with any name and address combination."""
        addr = Address("456 Oak Ave", "Shelbyville")
        emp = Employee("Bob", addr)
        self.assertEqual(
            emp.full_info(), "Bob, 456 Oak Ave, Shelbyville",
            "full_info() should correctly combine name and address fields"
        )

    def test_employee_does_not_inherit_address(self):
        """Employee should use composition, not inheritance."""
        self.assertFalse(
            issubclass(Employee, Address),
            "Employee should NOT inherit from Address — use composition (has-a)"
        )


if __name__ == "__main__":
    unittest.main()
