"""
Exercise 23: Calling super().__init__

Create a `Vehicle` base class and an `ElectricCar` subclass that extends
the parent's __init__ using super().

Requirements:
    - Vehicle with __init__(self, brand, model) storing both as attributes
    - ElectricCar(Vehicle) with __init__(self, brand, model, battery_kwh)
      that calls super().__init__(brand, model) and also stores battery_kwh

Example:
    >>> car = ElectricCar("Tesla", "Model 3", 75)
    >>> car.brand
    'Tesla'
    >>> car.model
    'Model 3'
    >>> car.battery_kwh
    75
"""


# TODO: Define the Vehicle class with __init__(self, brand, model)
# TODO: Define the ElectricCar class inheriting from Vehicle
# FIXME: ElectricCar.__init__ must call super().__init__(brand, model)
# FIXME: ElectricCar.__init__ must also store battery_kwh
