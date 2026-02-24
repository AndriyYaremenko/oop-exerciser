# Chapter 11: SOLID Principles

## Overview

SOLID is an acronym for five design principles that help you write maintainable, flexible, and understandable object-oriented code. They were popularized by Robert C. Martin ("Uncle Bob") and apply across programming languages, though we will look at each through a Python lens.

| Letter | Principle | One-line summary |
|--------|-----------|-----------------|
| **S** | Single Responsibility | A class should have one reason to change. |
| **O** | Open/Closed | Open for extension, closed for modification. |
| **L** | Liskov Substitution | Subtypes must be substitutable for their base types. |
| **I** | Interface Segregation | Don't force clients to depend on methods they don't use. |
| **D** | Dependency Inversion | Depend on abstractions, not concrete implementations. |

These are not rigid laws. They are guidelines that, when applied with judgment, lead to better code.

---

## S -- Single Responsibility Principle

> "A class should have only one reason to change."

This means each class should do one thing. If a class handles both business logic and file I/O, it has two reasons to change: the business rules might change, and the file format might change. Split it.

### Violation:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_pay(self):
        return self.salary / 12

    def save_to_database(self):
        # Database logic mixed into the domain class
        print(f"INSERT INTO employees VALUES ('{self.name}', {self.salary})")

    def generate_report(self):
        # Reporting logic also mixed in
        return f"Employee Report\nName: {self.name}\nMonthly Pay: ${self.calculate_pay():.2f}"
```

This class changes if pay calculation changes, if the database schema changes, OR if the report format changes. Three responsibilities.

### Fixed:

```python
class Employee:
    """Knows about employee data and pay calculation."""
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_pay(self):
        return self.salary / 12

class EmployeeRepository:
    """Knows about storing employees."""
    def save(self, employee):
        print(f"INSERT INTO employees VALUES ('{employee.name}', {employee.salary})")

class EmployeeReportGenerator:
    """Knows about formatting reports."""
    def generate(self, employee):
        return f"Employee Report\nName: {employee.name}\nMonthly Pay: ${employee.calculate_pay():.2f}"

# Each class has ONE reason to change
emp = Employee("Alice", 96000)
EmployeeRepository().save(emp)
print(EmployeeReportGenerator().generate(emp))
```

### How to spot violations:

- The class has methods that do unrelated things (data + formatting + storage).
- You find yourself describing the class with "and" ("it calculates pay *and* saves to the database *and* generates reports").
- Changing one feature requires editing a class that handles other features too.

---

## O -- Open/Closed Principle

> "Software entities should be open for extension, but closed for modification."

You should be able to add new behavior without modifying existing, tested code. In practice, this means using polymorphism so that new functionality is added by writing new classes, not by editing old ones.

### Violation:

```python
class DiscountCalculator:
    def calculate(self, customer_type, amount):
        if customer_type == "regular":
            return amount * 0.05
        elif customer_type == "premium":
            return amount * 0.10
        elif customer_type == "vip":
            return amount * 0.20
        # Every new customer type requires modifying this method
```

Adding a "corporate" discount means editing `DiscountCalculator`. If this class is tested and deployed, you risk breaking existing logic.

### Fixed:

```python
from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate(self, amount):
        pass

class RegularDiscount(DiscountStrategy):
    def calculate(self, amount):
        return amount * 0.05

class PremiumDiscount(DiscountStrategy):
    def calculate(self, amount):
        return amount * 0.10

class VIPDiscount(DiscountStrategy):
    def calculate(self, amount):
        return amount * 0.20

# Adding "corporate" means creating a NEW class — no existing code is modified
class CorporateDiscount(DiscountStrategy):
    def calculate(self, amount):
        return amount * 0.25

# Usage
def apply_discount(strategy: DiscountStrategy, amount: float) -> float:
    discount = strategy.calculate(amount)
    return amount - discount

print(apply_discount(VIPDiscount(), 100))        # 80.0
print(apply_discount(CorporateDiscount(), 100))   # 75.0
```

The `apply_discount` function never changes. New discount types are added by creating new classes.

---

## L -- Liskov Substitution Principle

> "Objects of a superclass should be replaceable with objects of its subclasses without breaking the program."

Named after Barbara Liskov, this principle says: if code works with a base class, it must also work correctly with any subclass. Subclasses must honor the contract established by the parent.

### Violation: The Classic Rectangle/Square Problem

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, w):
        self.width = w

    def set_height(self, h):
        self.height = h

    def area(self):
        return self.width * self.height

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, w):
        self.width = w
        self.height = w  # Must keep it square

    def set_height(self, h):
        self.width = h   # Must keep it square
        self.height = h

# Code that works with Rectangle:
def test_area(rect):
    rect.set_width(5)
    rect.set_height(10)
    assert rect.area() == 50  # 5 * 10 = 50

test_area(Rectangle(1, 1))  # Passes
test_area(Square(1))         # FAILS! area() returns 100 because set_height changed width
```

`Square` changes the behavior of `set_width` and `set_height` in a way that surprises code written for `Rectangle`. It violates LSP.

### Fixed:

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

# Both are Shapes, each with its own correct behavior
# No code assumes one can be used in place of the other
```

### How to check for LSP violations:

- Does the subclass throw exceptions the parent does not?
- Does the subclass silently change behavior in surprising ways?
- Does the subclass restrict what inputs are valid compared to the parent?
- Would code using the parent class break if given a subclass instance?

---

## I -- Interface Segregation Principle

> "Clients should not be forced to depend on methods they do not use."

In languages like Java, this means splitting large interfaces into smaller ones. In Python, this translates to: don't create classes with many methods that most users don't need. Use multiple small ABCs instead of one large one.

### Violation:

```python
from abc import ABC, abstractmethod

class Worker(ABC):
    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def sleep(self):
        pass

class Robot(Worker):
    def work(self):
        return "Working..."

    def eat(self):
        pass  # Robots don't eat, but forced to implement

    def sleep(self):
        pass  # Robots don't sleep, but forced to implement
```

`Robot` is forced to provide empty implementations for methods that make no sense for it.

### Fixed:

```python
from abc import ABC, abstractmethod

class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Feedable(ABC):
    @abstractmethod
    def eat(self):
        pass

class Sleepable(ABC):
    @abstractmethod
    def sleep(self):
        pass

class Human(Workable, Feedable, Sleepable):
    def work(self):
        return "Working..."

    def eat(self):
        return "Eating..."

    def sleep(self):
        return "Sleeping..."

class Robot(Workable):
    def work(self):
        return "Working..."
    # No eat() or sleep() — not needed, not forced
```

Python's duck typing naturally supports ISP because you don't need formal interfaces at all. But when you do use ABCs, keep them small and focused.

---

## D -- Dependency Inversion Principle

> "High-level modules should not depend on low-level modules. Both should depend on abstractions."

High-level code (business logic) should not directly import or instantiate low-level code (database drivers, file handlers, API clients). Instead, both should depend on an abstract interface.

### Violation:

```python
import sqlite3

class UserService:
    def __init__(self):
        # High-level UserService directly depends on low-level sqlite3
        self.conn = sqlite3.connect("users.db")

    def get_user(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        return cursor.fetchone()
```

`UserService` is welded to SQLite. You cannot test it without a real database. You cannot switch to PostgreSQL without rewriting the service.

### Fixed:

```python
from abc import ABC, abstractmethod

# Abstraction that both sides depend on
class UserRepository(ABC):
    @abstractmethod
    def get_user(self, user_id):
        pass

# Low-level module implements the abstraction
class SQLiteUserRepository(UserRepository):
    def __init__(self, db_path):
        import sqlite3
        self.conn = sqlite3.connect(db_path)

    def get_user(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        return cursor.fetchone()

# High-level module depends on the abstraction, not the implementation
class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_user(self, user_id):
        return self.repository.get_user(user_id)

# Production
service = UserService(SQLiteUserRepository("users.db"))

# Testing — no real database needed
class FakeUserRepository(UserRepository):
    def __init__(self):
        self.users = {1: ("Alice",), 2: ("Bob",)}

    def get_user(self, user_id):
        return self.users.get(user_id)

test_service = UserService(FakeUserRepository())
print(test_service.get_user(1))  # ('Alice',)
```

The dependency arrow is inverted: instead of `UserService -> sqlite3`, both `UserService` and `SQLiteUserRepository` depend on the `UserRepository` abstraction.

---

## How SOLID Improves Maintainability

Here is how each principle contributes to a healthy codebase:

| Principle | What It Prevents | What It Enables |
|-----------|-----------------|-----------------|
| **SRP** | Classes that are hard to understand and change | Focused classes that are easy to test and modify |
| **OCP** | Risky modifications to existing code when adding features | Extending behavior by adding new code, not changing old code |
| **LSP** | Subtle bugs from subclasses that break parent assumptions | Safe polymorphism where any subtype works correctly |
| **ISP** | Bloated interfaces forcing irrelevant method stubs | Lean, focused interfaces that are easy to implement |
| **DIP** | Tight coupling to specific implementations | Flexible, testable code that can swap implementations |

### Applying SOLID in practice

You do not need to apply all five principles to every class. Use them as a lens for evaluating design decisions:

```python
# Before writing a class, ask:
# - Does it have a single, clear purpose? (SRP)
# - Can I add new behavior without editing it? (OCP)
# - Can subclasses be used interchangeably? (LSP)
# - Am I forcing dependents to implement things they don't need? (ISP)
# - Am I depending on concrete implementations? (DIP)
```

The principles overlap and reinforce each other. Following SRP makes OCP easier. DIP supports OCP. ISP is related to SRP at the interface level. Think of them as a toolkit, not a checklist.

---

## Key Concepts

- **SRP**: One class, one job, one reason to change. Split classes that do too much.
- **OCP**: Add new behavior by writing new classes, not editing existing ones. Use polymorphism.
- **LSP**: Subclasses must be drop-in replacements for their parent. Don't violate the parent's contract.
- **ISP**: Keep interfaces small and specific. In Python, use multiple small ABCs or rely on duck typing.
- **DIP**: Depend on abstractions. Inject dependencies rather than hardcoding them.
- SOLID principles are guidelines, not rigid rules. Apply them when they make the code simpler and clearer.
- Over-engineering is a real risk. Don't add abstractions until you need them.

---

## Common Mistakes

**1. Over-applying SRP and creating too many tiny classes.**

```python
# Too far — this is worse than having a slightly larger class
class NameValidator:
    def validate(self, name): ...

class NameFormatter:
    def format(self, name): ...

class NameSaver:
    def save(self, name): ...

# Sometimes a single class with a few related methods is fine
class NameService:
    def validate(self, name): ...
    def format(self, name): ...
    def save(self, name): ...
```

The goal is clarity, not the smallest possible classes.

**2. Misunderstanding OCP as "never change existing code."**

OCP does not mean you never fix bugs or refactor existing classes. It means: design your systems so that *new features* can be added via extension (new classes, new strategies) rather than by modifying existing, tested logic.

**3. Violating LSP by adding preconditions in subclasses.**

```python
class Bird:
    def fly(self, distance):
        return f"Flying {distance} km"

class Penguin(Bird):
    def fly(self, distance):
        raise NotImplementedError("Penguins can't fly!")  # Breaks LSP
```

Code that calls `bird.fly(100)` will crash for penguins. Fix: restructure the hierarchy so only flying birds have a `fly()` method.

---

## Exercises

| Exercise | Topic | Description |
|----------|-------|-------------|
| ex44 | Single Responsibility | You are given a `Journal` class that stores entries, saves to file, and loads from file. Refactor it into separate classes: `Journal` (stores entries), `JournalFileManager` (handles save/load). Each class should have exactly one responsibility. |
| ex45 | Open/Closed | Create a `ShippingCostCalculator` system. Define a `ShippingMethod` ABC with a `calculate(weight)` method. Implement `StandardShipping`, `ExpressShipping`, and `OvernightShipping`. Write a `calculate_total_shipping(items, method)` function that works with any method — including future ones — without modification. |
| ex46 | Liskov Substitution | Create a `Bird` base class with a `move()` method. Implement `Sparrow` (flies), `Penguin` (swims), and `Ostrich` (runs). Each returns a string describing its movement. Ensure all birds can be used interchangeably in a `migrate(birds, distance)` function that calls `move()` on each bird. |
| ex47 | Dependency Inversion | Build a `NotificationService` that depends on a `MessageSender` ABC (not on any concrete sender). Implement `EmailSender`, `SMSSender`, and a `MockSender` for testing. Write a test that uses `MockSender` to verify notifications are sent correctly without any real email or SMS infrastructure. |
