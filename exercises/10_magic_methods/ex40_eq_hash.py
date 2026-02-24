"""
Exercise 40: __eq__ and __hash__

__eq__ defines equality (==). __hash__ lets objects be used as dictionary keys
or in sets. If two objects are equal, they MUST have the same hash.

Requirements:
    - Create a class `Point` with __init__(self, x, y).
    - __eq__ returns True when both x and y match.
    - __hash__ returns hash((self.x, self.y)).
    - Two Points with the same x, y should be equal and usable as dict keys.

Example:
    >>> p1 = Point(1, 2)
    >>> p2 = Point(1, 2)
    >>> p1 == p2
    True
    >>> {p1: "A", p2: "B"}
    {Point(1, 2): 'B'}
"""


# TODO: Define the Point class
# FIXME: Implement __init__ to store x and y
# FIXME: Implement __eq__ comparing x and y values
# FIXME: Implement __hash__ returning hash of the (x, y) tuple
