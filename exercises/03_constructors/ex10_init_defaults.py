"""
Exercise 10: Default Parameter Values in __init__
===================================================

Just like regular functions, `__init__` parameters can have default values.
This lets callers omit arguments they are happy with the default for.

Your task:
    Define a class called `Connection` with:
        __init__(self, host, port=8080, secure=False)
    Store all three as instance attributes: self.host, self.port, self.secure.

Example:
    >>> c = Connection("localhost")
    >>> c.host, c.port, c.secure
    ('localhost', 8080, False)
    >>> c2 = Connection("example.com", port=443, secure=True)
    >>> c2.port, c2.secure
    (443, True)
"""

# TODO: Define a class Connection with __init__(self, host, port=8080, secure=False).
#       Store all three values as instance attributes.
