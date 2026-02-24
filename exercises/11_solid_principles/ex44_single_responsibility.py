"""
Exercise 44: Single Responsibility Principle (SRP)

Each class should have ONE reason to change. The bad example below bundles
user creation, emailing, and database saving into a single class:

BAD (do NOT use this):
    class UserManager:
        def __init__(self):
            self.users = []

        def create_user(self, name, email):
            user = {"name": name, "email": email}
            self.users.append(user)          # DB responsibility
            print(f"Welcome {name}!")         # Email responsibility
            return user

Refactor into classes with a single responsibility each.

Requirements:
    - Create a class `User` with __init__(self, name, email).
    - Create a class `UserRepository` with:
        - __init__(self) initialising an empty users list
        - save(self, user) appending the user to the list
        - find(self, name) returning the first user with that name, or None
    - Create a class `EmailService` with:
        - __init__(self) initialising an empty sent list
        - send_welcome(self, user) appending f"Welcome {user.name}!" to sent
          and returning the message string
    - Create a function `create_user(name, email, repo, email_service)` that:
        1. Creates a User
        2. Saves it via repo.save(user)
        3. Sends welcome via email_service.send_welcome(user)
        4. Returns the user

Example:
    >>> repo = UserRepository()
    >>> email_svc = EmailService()
    >>> user = create_user("Alice", "a@b.com", repo, email_svc)
    >>> user.name
    'Alice'
    >>> repo.find("Alice").email
    'a@b.com'
    >>> email_svc.sent
    ['Welcome Alice!']
"""


# TODO: Define the User class
# FIXME: Implement __init__ storing name and email


# TODO: Define the UserRepository class
# FIXME: Implement __init__ with an empty users list
# FIXME: Implement save() to append a user
# FIXME: Implement find() to locate a user by name


# TODO: Define the EmailService class
# FIXME: Implement __init__ with an empty sent list
# FIXME: Implement send_welcome() to record and return the message


# TODO: Define the create_user function
# FIXME: Create user, save, send welcome, return user
