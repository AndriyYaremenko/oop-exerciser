"""
Exercise 46: Liskov Substitution Principle (LSP)

Any subclass should be usable wherever its parent class is expected, without
breaking the program.

BAD (violates LSP):
    class Bird:
        def fly(self):
            return "Flying"

    class Penguin(Bird):
        def fly(self):
            raise Exception("Penguins can't fly!")   # Breaks code that calls fly()

FIX: Redesign the hierarchy so every subclass honours the contract.

Requirements:
    - Create a base class `Bird` with method move(self) (can return anything,
      or be overridden).
    - Create `FlyingBird(Bird)` with move returning "Flying".
    - Create `Penguin(Bird)` with move returning "Swimming".
    - Create a function `move_all(birds)` that takes a list of Bird instances
      and returns a list of bird.move() results.
    - All Bird subclasses must work correctly when passed to move_all.

Example:
    >>> birds = [FlyingBird(), Penguin()]
    >>> move_all(birds)
    ['Flying', 'Swimming']
"""


# TODO: Define the base Bird class
# FIXME: Implement move() with a sensible default or pass


# TODO: Define FlyingBird(Bird) with move returning "Flying"


# TODO: Define Penguin(Bird) with move returning "Swimming"


# TODO: Define move_all(birds) returning a list of move() results
