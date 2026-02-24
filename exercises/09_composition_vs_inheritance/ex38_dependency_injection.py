"""
Exercise 38: Dependency Injection

Dependency Injection (DI) means passing a dependency into a class rather than
letting the class create it. This makes the code flexible and testable because
you can swap implementations at runtime.

Requirements:
    - Create an abstract class `NotificationService` (ABC) with an abstract
      method send(self, message).
    - Create `EmailService(NotificationService)` whose send returns
      "Email: {message}".
    - Create `SMSService(NotificationService)` whose send returns
      "SMS: {message}".
    - Create `OrderProcessor` with __init__(self, notifier: NotificationService)
      and method process_order(self, order_id) that calls
      self.notifier.send(f"Order {order_id} processed") and returns the result.

Example:
    >>> processor = OrderProcessor(EmailService())
    >>> processor.process_order(42)
    'Email: Order 42 processed'
"""

from abc import ABC, abstractmethod


# TODO: Define the abstract NotificationService class
# FIXME: Declare the abstract method send(self, message)


# TODO: Define EmailService(NotificationService)
# FIXME: Implement send() returning "Email: {message}"


# TODO: Define SMSService(NotificationService)
# FIXME: Implement send() returning "SMS: {message}"


# TODO: Define OrderProcessor that receives a notifier via DI
# FIXME: Implement __init__ to store the notifier
# FIXME: Implement process_order() to delegate to the notifier
