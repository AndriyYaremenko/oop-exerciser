"""Tests for Exercise 18: Private by Convention (Single Underscore)"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises", "05_encapsulation"))
from ex18_private_convention import BankAccount


class TestBankAccount(unittest.TestCase):
    """Tests for the BankAccount class with single-underscore convention."""

    def test_owner_stored(self):
        """BankAccount should store the owner as a public attribute."""
        acct = BankAccount("Alice")
        self.assertEqual(
            acct.owner, "Alice",
            "BankAccount.owner should store the owner name"
        )

    def test_default_balance_is_zero(self):
        """Default balance should be 0 when not specified."""
        acct = BankAccount("Alice")
        self.assertEqual(
            acct.get_balance(), 0,
            "Default balance should be 0 when no initial balance is provided"
        )

    def test_initial_balance(self):
        """BankAccount should accept an initial balance."""
        acct = BankAccount("Alice", 100)
        self.assertEqual(
            acct.get_balance(), 100,
            "get_balance() should return the initial balance passed to __init__"
        )

    def test_deposit_adds_to_balance(self):
        """deposit() should increase the balance by the given amount."""
        acct = BankAccount("Alice", 100)
        acct.deposit(50)
        self.assertEqual(
            acct.get_balance(), 150,
            "After depositing 50 into an account with 100, balance should be 150"
        )

    def test_multiple_deposits(self):
        """Multiple deposits should accumulate correctly."""
        acct = BankAccount("Bob", 0)
        acct.deposit(25)
        acct.deposit(75)
        self.assertEqual(
            acct.get_balance(), 100,
            "After depositing 25 and 75, balance should be 100"
        )

    def test_balance_uses_underscore_convention(self):
        """The balance attribute should use the single-underscore convention (_balance)."""
        acct = BankAccount("Alice", 100)
        self.assertTrue(
            hasattr(acct, "_balance"),
            "BankAccount should store balance as _balance (single underscore convention)"
        )
        self.assertEqual(
            acct._balance, 100,
            "_balance should be accessible (convention, not enforcement)"
        )


if __name__ == "__main__":
    unittest.main()
