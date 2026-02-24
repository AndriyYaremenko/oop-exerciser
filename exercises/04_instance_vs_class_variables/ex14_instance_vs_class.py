"""
Exercise 14: Instance vs Class Variable Shadowing
===================================================

When you set an attribute on an *instance*, it creates an instance variable
that *shadows* (hides) the class variable of the same name -- but only for
that particular instance.  The class variable itself stays unchanged.

Your task:
    1. Define a class called `Flower` with a class variable `color = "red"`.
    2. Create an instance called `rose`.
    3. Set `rose.color = "white"`.

After this, `rose.color` should be "white" but `Flower.color` should
still be "red".

Example:
    >>> rose.color
    'white'
    >>> Flower.color
    'red'
"""

# TODO: Define a class Flower with a class variable color = "red".


# TODO: Create an instance called rose.


# FIXME: Set rose.color to "white".
