"""
Exercise 26: Method Resolution Order (MRO)

Create a diamond inheritance hierarchy and determine the MRO.

Requirements:
    - Class A with method who(self) returning "A"
    - Class B(A) with who(self) returning "B"
    - Class C(A) with who(self) returning "C"
    - Class D(B, C) -- does NOT override who()
    - Variable `mro_list` containing the MRO of D as a list of class name
      strings: ["D", "B", "C", "A", "object"]

The Method Resolution Order (MRO) determines which method is called when
multiple parent classes define the same method. Python uses the C3
linearization algorithm.

Example:
    >>> d = D()
    >>> d.who()
    'B'
    >>> mro_list
    ['D', 'B', 'C', 'A', 'object']
"""


# TODO: Define class A with who() returning "A"
# TODO: Define class B(A) with who() returning "B"
# TODO: Define class C(A) with who() returning "C"
# TODO: Define class D(B, C) -- do NOT override who()
# FIXME: Create variable mro_list with the MRO of D as a list of class name strings
# Hint: You can use [cls.__name__ for cls in D.__mro__] or figure it out manually
