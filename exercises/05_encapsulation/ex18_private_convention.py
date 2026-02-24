"""
Exercise 18: Private by Convention (Single Underscore)

Create a class called `BankAccount` that uses the single-underscore convention
to indicate a "private" attribute.

Requirements:
    - __init__(self, owner, _balance=0) stores owner (public) and _balance
      (private by convention, using single underscore prefix)
    - deposit(self, amount) adds the amount to _balance
    - get_balance(self) returns the current _balance

The single underscore prefix is a Python convention signaling that an attribute
is intended for internal use. It is NOT enforced by the language.

Example:
    >>> acct = BankAccount("Alice", 100)
    >>> acct.owner
    'Alice'
    >>> acct.get_balance()
    100
    >>> acct.deposit(50)
    >>> acct.get_balance()
    150
"""


# TODO: Define the BankAccount class
# FIXME: Implement __init__ with owner (public) and _balance (private by convention)
# FIXME: Implement deposit(self, amount) to add to _balance
# FIXME: Implement get_balance(self) to return _balance
