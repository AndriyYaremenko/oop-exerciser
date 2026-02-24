"""
Exercise 41: Comparison Operators with functools.total_ordering

functools.total_ordering lets you define only __eq__ and one comparison method
(like __lt__) and it automatically generates __le__, __gt__, __ge__.

Requirements:
    - Import functools.total_ordering and apply the decorator.
    - Create a class `Student` with __init__(self, name, gpa).
    - Implement __eq__ based on gpa only.
    - Implement __lt__ based on gpa (lower gpa is "less than").
    - The decorator fills in the remaining comparison operators.

Example:
    >>> s1 = Student("Alice", 3.5)
    >>> s2 = Student("Bob", 3.9)
    >>> s1 < s2
    True
    >>> s1 >= s2
    False
"""

from functools import total_ordering


# TODO: Apply the @total_ordering decorator
# TODO: Define the Student class
# FIXME: Implement __init__ to store name and gpa
# FIXME: Implement __eq__ comparing gpa values
# FIXME: Implement __lt__ comparing gpa values
