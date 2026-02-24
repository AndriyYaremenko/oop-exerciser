"""
Exercise 28: Duck Typing

Create unrelated classes that share a common method, and a function that
works with any object implementing that method.

Requirements:
    - File class with read(self) returning "file data"
    - Database class with read(self) returning "db data"
    - Function read_data(source) that calls source.read() and returns the result

"If it looks like a duck and quacks like a duck, it's a duck." -- Python
doesn't require formal interfaces; any object with the right method works.

Example:
    >>> read_data(File())
    'file data'
    >>> read_data(Database())
    'db data'
"""


# TODO: Define the File class with read() returning "file data"
# TODO: Define the Database class with read() returning "db data"
# FIXME: Implement read_data(source) that calls source.read() and returns the result
