"""
Exercise 49: Mini-Project — Shape Hierarchy

Build a hierarchy of shapes using abstract classes, polymorphism, and
comparison operators.

Requirements:
    - Import math for pi and sqrt.
    - Create an abstract class `Shape` (ABC) with:
        - abstract method area(self)
        - abstract method perimeter(self)
    - Create `Circle(Shape)` with __init__(self, radius) implementing both.
        - area = pi * r^2, perimeter = 2 * pi * r
    - Create `Rectangle(Shape)` with __init__(self, width, height).
        - area = width * height, perimeter = 2 * (width + height)
    - Create `Triangle(Shape)` with __init__(self, a, b, c) — the three sides.
        - perimeter = a + b + c
        - area via Heron's formula: sqrt(s*(s-a)*(s-b)*(s-c)) where s = perimeter/2
    - Implement __lt__ on Shape comparing by area.
    - Create a function `sort_by_area(shapes)` returning a new list sorted by area
      (ascending).

Example:
    >>> shapes = [Circle(5), Rectangle(3, 4), Triangle(3, 4, 5)]
    >>> [type(s).__name__ for s in sort_by_area(shapes)]
    ['Triangle', 'Rectangle', 'Circle']
"""

import math
from abc import ABC, abstractmethod


# TODO: Define the abstract Shape class with area(), perimeter(), and __lt__
# FIXME: Implement __lt__ to compare shapes by area


# TODO: Define Circle(Shape)
# FIXME: Implement __init__, area, and perimeter


# TODO: Define Rectangle(Shape)
# FIXME: Implement __init__, area, and perimeter


# TODO: Define Triangle(Shape) using Heron's formula for area
# FIXME: Implement __init__, area, and perimeter


# TODO: Define sort_by_area(shapes) returning a sorted list
