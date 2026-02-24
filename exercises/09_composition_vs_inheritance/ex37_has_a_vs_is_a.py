"""
Exercise 37: Has-A vs Is-A Relationships

"Is-A" uses inheritance: a Dog IS-A Animal.
"Has-A" uses composition: an Employee HAS-A Address.

BAD approach (do NOT do this):
    # class Employee(Address):   # WRONG! An employee is NOT an address.
    #     pass

GOOD approach — use composition so that Employee *contains* an Address.

Requirements:
    - Create a class `Address` with __init__(self, street, city) storing both
      as public attributes.
    - Create a class `Employee` with __init__(self, name, address) where
      address is an Address instance.
    - Employee has a method full_info(self) that returns
      "{name}, {address.street}, {address.city}".

Example:
    >>> addr = Address("123 Main St", "Springfield")
    >>> emp = Employee("Alice", addr)
    >>> emp.full_info()
    'Alice, 123 Main St, Springfield'
"""


# TODO: Define the Address class
# FIXME: Implement __init__ to store street and city


# TODO: Define the Employee class using composition (has-an Address)
# FIXME: Implement __init__ to store name and address
# FIXME: Implement full_info() returning the formatted string
