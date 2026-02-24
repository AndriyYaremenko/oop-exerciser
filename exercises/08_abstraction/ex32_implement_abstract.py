"""
Exercise 32: Implementing Abstract Classes

Create an abstract Shape class and two concrete implementations: Circle
and Rectangle.

Requirements:
    - Shape(ABC) with abstract methods area(self) and perimeter(self)
    - Circle(Shape) with __init__(self, radius):
        - area() returns math.pi * radius ** 2
        - perimeter() returns 2 * math.pi * radius
    - Rectangle(Shape) with __init__(self, width, height):
        - area() returns width * height
        - perimeter() returns 2 * (width + height)

Example:
    >>> import math
    >>> c = Circle(5)
    >>> round(c.area(), 2)
    78.54
    >>> r = Rectangle(4, 3)
    >>> r.area()
    12
    >>> r.perimeter()
    14
"""

import math
from abc import ABC, abstractmethod


# TODO: Define abstract class Shape(ABC) with area() and perimeter()
# TODO: Define Circle(Shape) implementing area and perimeter using math.pi
# TODO: Define Rectangle(Shape) implementing area and perimeter
