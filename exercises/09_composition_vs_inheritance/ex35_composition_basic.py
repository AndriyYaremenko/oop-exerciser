"""
Exercise 35: Basic Composition

Composition means building complex objects by combining simpler ones. Instead
of inheriting behavior, a class *contains* an instance of another class and
delegates work to it.

Requirements:
    - Create a class `Engine` with __init__(self, horsepower) that stores
      horsepower as an attribute.
    - Engine has a method start(self) returning "Engine started ({horsepower}hp)".
    - Create a class `Car` with __init__(self, brand, engine) where engine is
      an Engine instance, stored as an attribute.
    - Car has a method start(self) that returns "{brand}: {engine.start()}".

Example:
    >>> engine = Engine(150)
    >>> car = Car("Toyota", engine)
    >>> car.start()
    'Toyota: Engine started (150hp)'
"""


# TODO: Define the Engine class
# FIXME: Implement __init__ to store horsepower
# FIXME: Implement start() to return the formatted string


# TODO: Define the Car class that uses composition (has-an Engine)
# FIXME: Implement __init__ to store brand and engine
# FIXME: Implement start() to delegate to the engine's start method
