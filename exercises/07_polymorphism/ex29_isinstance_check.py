"""
Exercise 29: isinstance() Checks

Create a class hierarchy and a function that classifies objects using
isinstance() checks.

Requirements:
    - Animal base class
    - Dog(Animal) subclass
    - Cat(Animal) subclass
    - Function classify(obj) that returns:
        - "dog" if obj is an instance of Dog
        - "cat" if obj is an instance of Cat
        - "animal" if obj is an instance of Animal (but not Dog or Cat)
        - "unknown" otherwise

Important: Check Dog and Cat BEFORE Animal, since Dog and Cat are also
Animals (isinstance checks from most specific to least specific).

Example:
    >>> classify(Dog())
    'dog'
    >>> classify(Cat())
    'cat'
    >>> classify(Animal())
    'animal'
    >>> classify("hello")
    'unknown'
"""


# TODO: Define the Animal class
# TODO: Define Dog(Animal)
# TODO: Define Cat(Animal)
# FIXME: Implement classify(obj) with isinstance checks in the right order
