"""
Exercise 36: Delegation Pattern

Delegation is when an object hands off a task to another object it contains.
The outer class exposes a method that simply calls the corresponding method on
an inner (composed) object.

Requirements:
    - Create a class `Logger` with:
        - __init__(self) that initialises self.logs as an empty list
        - log(self, message) that appends message to self.logs
        - get_logs(self) that returns self.logs
    - Create a class `App` with:
        - __init__(self, logger) that stores the logger instance
        - do_something(self) that calls self.logger.log("Action performed")
          and returns "Done"
        - get_logs(self) that delegates to self.logger.get_logs()

Example:
    >>> logger = Logger()
    >>> app = App(logger)
    >>> app.do_something()
    'Done'
    >>> app.get_logs()
    ['Action performed']
"""


# TODO: Define the Logger class
# FIXME: Implement __init__ with an empty logs list
# FIXME: Implement log() to append a message
# FIXME: Implement get_logs() to return the list


# TODO: Define the App class that delegates logging to a Logger
# FIXME: Implement __init__ to store the logger
# FIXME: Implement do_something() to log and return "Done"
# FIXME: Implement get_logs() to delegate to the logger
