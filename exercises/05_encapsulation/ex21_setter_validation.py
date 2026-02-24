"""
Exercise 21: Setter Validation

Create a class called `Student` that uses a property with validation.

Requirements:
    - __init__(self, grade) sets the grade using the property setter
    - `grade` property (getter) returns the stored grade value
    - `grade` property (setter) validates that grade is between 0 and 100
      (inclusive). If not, it raises a ValueError.

Example:
    >>> s = Student(85)
    >>> s.grade
    85
    >>> s.grade = 95
    >>> s.grade
    95
    >>> s.grade = 150   # raises ValueError
    >>> Student(-5)     # raises ValueError
"""


# TODO: Define the Student class
# FIXME: Implement the grade property with getter and setter
# FIXME: Setter should raise ValueError if grade is not between 0 and 100
# FIXME: __init__ should use the property setter to validate on creation
