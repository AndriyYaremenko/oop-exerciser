"""
Exercise 45: Open/Closed Principle (OCP)

Classes should be open for extension but closed for modification. Instead of
modifying existing code to add new discount types, create new subclasses.

Requirements:
    - Create a base class `Discount` with method apply(self, price) that
      returns price unchanged.
    - Create `PercentDiscount(Discount)` with __init__(self, percent) and
      apply returning price * (1 - percent / 100).
    - Create `FixedDiscount(Discount)` with __init__(self, amount) and
      apply returning max(0, price - amount).
    - Create a function `calculate_total(price, discounts)` that applies each
      discount in the list sequentially to the running price and returns the
      final price.

Example:
    >>> discounts = [PercentDiscount(10), FixedDiscount(5)]
    >>> calculate_total(100, discounts)
    85.0
"""


# TODO: Define the base Discount class
# FIXME: Implement apply() returning price as-is


# TODO: Define PercentDiscount(Discount)
# FIXME: Implement __init__ storing percent
# FIXME: Implement apply() returning the discounted price


# TODO: Define FixedDiscount(Discount)
# FIXME: Implement __init__ storing amount
# FIXME: Implement apply() returning max(0, price - amount)


# TODO: Define the calculate_total function
# FIXME: Apply each discount in sequence and return the final price
