# Chapter 12: Mini-Projects -- Putting It All Together

## How to Approach OOP Design

Building a real system is different from implementing a single class. Before writing code, you need to decide what the classes are, how they relate, and which patterns to use. Here is a practical process.

### Step 1: Identify the Nouns

Read the requirements and highlight the nouns. Each noun is a candidate for a class.

> "A library has books and members. Members can borrow and return books. The library tracks which books are available."

Nouns: Library, Book, Member. These become your classes.

### Step 2: Identify the Verbs

Verbs become methods. "Borrow" and "return" are methods. "Tracks" suggests the Library maintains state.

### Step 3: Determine Relationships

Ask: is it "is-a" or "has-a"?

- A Library *has* Books and Members (composition).
- A Book *is not* a Library. A Member *is not* a Book.
- If you had FictionBook and NonFictionBook, those would *be* Books (inheritance).

### Step 4: Apply Principles

- **SRP**: Does each class have one job?
- **OCP**: Can you add new book types without modifying Library?
- **DIP**: Does Library depend on abstractions or specific implementations?

```python
# Quick sketch before coding
# Library -> has many Books, has many Members
# Member -> can borrow Book, has list of borrowed Books
# Book -> has title, author, available status
```

---

## Identifying Classes from Requirements

Here is a more detailed example. Given this requirement:

> "Build an online store. Products have names and prices. Customers have a shopping cart. The cart calculates totals with applicable discounts. Orders are placed from carts and have a shipping address."

**Classes identified:**

| Class | Responsibility | Relationships |
|-------|---------------|---------------|
| `Product` | Store name and price | Independent |
| `Cart` | Hold products, calculate totals | Has Products, uses Discount |
| `Customer` | Customer info, owns a cart | Has Cart |
| `Order` | Snapshot of a purchase | Has Products, has Address |
| `Address` | Shipping address | Independent |
| `Discount` (ABC) | Calculate discount amounts | Used by Cart |

**Design decisions:**
- `Cart` **has** Products (composition, not inheritance).
- `Discount` should be an ABC so new discount types can be added (OCP).
- `Order` is created **from** a Cart, taking a snapshot of the items.

---

## Choosing Between Inheritance and Composition

Use this decision framework:

```
Is there a clear "is-a" relationship?
├── Yes: Is the hierarchy shallow (2-3 levels)?
│   ├── Yes: Inheritance is fine.
│   └── No: Flatten with composition.
└── No: Use composition.

Does the child need all parent methods?
├── Yes: Inheritance makes sense.
└── No: Use composition (don't inherit what you don't need).

Will you need to swap behavior at runtime?
├── Yes: Use composition (inject strategies).
└── No: Either can work.
```

---

## Applying SOLID in Practice

SOLID principles are most valuable when combined:

```python
from abc import ABC, abstractmethod

# SRP: Each class has one job
# OCP: New notification types don't require changing existing code
# DIP: NotificationService depends on abstraction, not concrete classes

class NotificationChannel(ABC):
    @abstractmethod
    def send(self, recipient, message):
        pass

class EmailChannel(NotificationChannel):
    def send(self, recipient, message):
        return f"Email to {recipient}: {message}"

class SMSChannel(NotificationChannel):
    def send(self, recipient, message):
        return f"SMS to {recipient}: {message}"

class NotificationService:
    def __init__(self, channels: list):
        self.channels = channels

    def notify(self, recipient, message):
        results = []
        for channel in self.channels:
            results.append(channel.send(recipient, message))
        return results

# Adding a new channel = new class, no existing code changes
class SlackChannel(NotificationChannel):
    def send(self, recipient, message):
        return f"Slack to #{recipient}: {message}"

service = NotificationService([EmailChannel(), SMSChannel(), SlackChannel()])
for result in service.notify("alice", "Your order shipped"):
    print(result)
```

---

## Mini-Project 1: Library System

**Concepts practiced:** Composition, encapsulation, SRP

A library system manages books, members, and borrowing. This project focuses on composing objects and encapsulating state properly.

### Key Design Points

- `Library` has a collection of `Book` objects and `Member` objects (composition).
- `Book` tracks its own availability status (encapsulation).
- `Member` tracks their own borrowed books.
- `Library` coordinates the borrowing process.

### Starter Architecture

```python
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self._is_available = True

    @property
    def is_available(self):
        return self._is_available

    def checkout(self):
        if not self._is_available:
            raise ValueError(f"'{self.title}' is already checked out")
        self._is_available = False

    def return_book(self):
        self._is_available = True

    def __repr__(self):
        status = "available" if self._is_available else "checked out"
        return f"Book({self.title!r}, {status})"


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self._borrowed_books = []

    @property
    def borrowed_books(self):
        return list(self._borrowed_books)  # Return a copy

    def borrow(self, book):
        book.checkout()
        self._borrowed_books.append(book)

    def return_book(self, book):
        if book not in self._borrowed_books:
            raise ValueError(f"{self.name} hasn't borrowed '{book.title}'")
        book.return_book()
        self._borrowed_books.remove(book)

    def __repr__(self):
        return f"Member({self.name!r}, books={len(self._borrowed_books)})"


class Library:
    def __init__(self, name):
        self.name = name
        self._books = []
        self._members = []

    def add_book(self, book):
        self._books.append(book)

    def register_member(self, member):
        self._members.append(member)

    def available_books(self):
        return [b for b in self._books if b.is_available]

    def find_book(self, title):
        for book in self._books:
            if book.title.lower() == title.lower():
                return book
        return None

    def __repr__(self):
        return f"Library({self.name!r}, books={len(self._books)}, members={len(self._members)})"


# Usage
lib = Library("City Library")
lib.add_book(Book("1984", "Orwell", "001"))
lib.add_book(Book("Dune", "Herbert", "002"))

alice = Member("Alice", "M001")
lib.register_member(alice)

book = lib.find_book("1984")
alice.borrow(book)
print(lib.available_books())  # [Book('Dune', available)]
print(alice)                   # Member('Alice', books=1)

alice.return_book(book)
print(lib.available_books())  # [Book('1984', available), Book('Dune', available)]
```

### What to Extend

- Add a borrowing limit (max 3 books per member).
- Add due dates and overdue detection.
- Add search by author or ISBN.
- Add a `Librarian` class that processes checkouts (SRP).

---

## Mini-Project 2: Shape Hierarchy

**Concepts practiced:** Abstraction, polymorphism, dunder methods

A shape system with an abstract base, concrete shapes, and rich operator support. This project focuses on ABCs and making objects behave like built-in types.

### Key Design Points

- `Shape` is an ABC with abstract `area()` and `perimeter()`.
- Each concrete shape implements the abstract methods.
- Dunder methods enable comparison, string representation, and arithmetic.

### Starter Architecture

```python
from abc import ABC, abstractmethod
from functools import total_ordering
import math

@total_ordering
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area() == other.area()

    def __lt__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area() < other.area()

    def __repr__(self):
        return f"{self.__class__.__name__}(area={self.area():.2f})"


class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

    def __repr__(self):
        return f"Circle(radius={self.radius})"

    def __add__(self, other):
        """Combine two circles into one with the combined area."""
        if not isinstance(other, Circle):
            return NotImplemented
        new_area = self.area() + other.area()
        new_radius = math.sqrt(new_area / math.pi)
        return Circle(new_radius)


class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def __mul__(self, factor):
        """Scale the rectangle by a factor."""
        return Rectangle(self.width * factor, self.height * factor)

    def __rmul__(self, factor):
        return self.__mul__(factor)


class Triangle(Shape):
    def __init__(self, a, b, c):
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Invalid triangle sides")
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c

    def __repr__(self):
        return f"Triangle(sides={self.a}, {self.b}, {self.c})"


# Polymorphism: process any shapes uniformly
shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 4, 5), Circle(3)]

print("All shapes:")
for s in shapes:
    print(f"  {s}: area={s.area():.2f}, perimeter={s.perimeter():.2f}")

print(f"\nLargest: {max(shapes)}")
print(f"Sorted: {sorted(shapes)}")

# Arithmetic
big_circle = Circle(3) + Circle(4)
print(f"\nCombined circle: {big_circle}")

scaled = Rectangle(2, 3) * 2
print(f"Scaled rectangle: {scaled}")
```

### What to Extend

- Add `Square` as a special case of `Rectangle`.
- Add `__str__` with user-friendly formatting.
- Add a `ShapeCollection` with `__len__`, `__getitem__`, `total_area()`.
- Add `__contains__` to check if a point is inside a shape.

---

## Mini-Project 3: Plugin System

**Concepts practiced:** ABCs, composition, Open/Closed Principle

A plugin system where new functionality is added without modifying core code. This project ties together abstraction, composition, and SOLID.

### Key Design Points

- `Plugin` is an ABC defining the plugin interface.
- `PluginManager` discovers, loads, and runs plugins (composition).
- Adding a new plugin means writing a new class — the manager never changes (OCP).

### Starter Architecture

```python
from abc import ABC, abstractmethod

class Plugin(ABC):
    @property
    @abstractmethod
    def name(self):
        """Return the plugin's name."""
        pass

    @abstractmethod
    def execute(self, data):
        """Process data and return the result."""
        pass

    def __repr__(self):
        return f"Plugin({self.name})"


class UpperCasePlugin(Plugin):
    @property
    def name(self):
        return "uppercase"

    def execute(self, data):
        return data.upper()


class ReversePlugin(Plugin):
    @property
    def name(self):
        return "reverse"

    def execute(self, data):
        return data[::-1]


class WordCountPlugin(Plugin):
    @property
    def name(self):
        return "word_count"

    def execute(self, data):
        count = len(data.split())
        return f"{data}\n[Word count: {count}]"


class PluginManager:
    def __init__(self):
        self._plugins = {}

    def register(self, plugin):
        if not isinstance(plugin, Plugin):
            raise TypeError(f"Expected a Plugin, got {type(plugin).__name__}")
        self._plugins[plugin.name] = plugin
        print(f"Registered plugin: {plugin.name}")

    def unregister(self, plugin_name):
        if plugin_name in self._plugins:
            del self._plugins[plugin_name]
            print(f"Unregistered plugin: {plugin_name}")

    def list_plugins(self):
        return list(self._plugins.keys())

    def run(self, plugin_name, data):
        if plugin_name not in self._plugins:
            raise KeyError(f"Plugin '{plugin_name}' not found")
        return self._plugins[plugin_name].execute(data)

    def run_pipeline(self, plugin_names, data):
        """Run multiple plugins in sequence, passing output to the next."""
        result = data
        for name in plugin_names:
            result = self.run(name, result)
        return result


# Usage
manager = PluginManager()
manager.register(UpperCasePlugin())
manager.register(ReversePlugin())
manager.register(WordCountPlugin())

print(manager.list_plugins())  # ['uppercase', 'reverse', 'word_count']

text = "Hello World"
print(manager.run("uppercase", text))   # HELLO WORLD
print(manager.run("reverse", text))     # dlroW olleH

# Pipeline: uppercase then reverse
print(manager.run_pipeline(["uppercase", "reverse"], text))  # DLROW OLLEH

# Adding a new plugin — NO changes to PluginManager
class CensorPlugin(Plugin):
    def __init__(self, banned_words):
        self._banned_words = banned_words

    @property
    def name(self):
        return "censor"

    def execute(self, data):
        result = data
        for word in self._banned_words:
            result = result.replace(word, "*" * len(word))
        return result

manager.register(CensorPlugin(["World"]))
print(manager.run("censor", text))  # Hello *****
```

### What to Extend

- Add plugin priority (run order).
- Add `enabled`/`disabled` state for plugins.
- Add plugin configuration (pass settings at registration).
- Add event-based plugins (plugins react to events, not just process data).
- Add error handling so one failing plugin does not crash the pipeline.

---

## Tips for Designing Real-World OOP Systems

### 1. Start simple, refactor when needed

Don't architect for imaginary future requirements. Start with the simplest design that works, then refactor when actual new requirements appear.

```python
# Start here
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

# Refactor to this ONLY when you actually need address separation
class Address:
    def __init__(self, street, city):
        self.street = street
        self.city = city

class User:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
```

### 2. Prefer composition by default

If you are unsure whether to use inheritance or composition, start with composition. You can always refactor later if inheritance turns out to be the better fit.

### 3. Keep classes small and focused

If a class has more than about 200 lines or 10 methods, consider splitting it. A class named `Manager`, `Handler`, or `Processor` that does many things is usually a sign to split.

### 4. Write tests alongside your classes

Tests force you to think about the public interface. If a class is hard to test, its design probably has problems (too many dependencies, too many responsibilities).

```python
# If your test setup looks like this, the design needs work:
def test_user():
    db = Database("localhost", 5432, "user", "pass")
    cache = RedisCache("localhost", 6379)
    logger = FileLogger("/var/log/app.log")
    email = SMTPClient("smtp.example.com", 587)
    user_service = UserService(db, cache, logger, email)  # Too many dependencies
```

### 5. Use Python's strengths

Python is not Java. You don't need an interface for everything. You don't need a factory for every object. Use duck typing when the contract is simple. Use ABCs when the contract is complex or you are building a framework.

```python
# Pythonic: just define the method
class MyPlugin:
    def execute(self, data):
        return data.upper()

# Over-engineered for Python: unnecessary abstract factory
class AbstractPluginFactory(ABC):
    @abstractmethod
    def create_plugin(self):
        pass
# ... usually not needed in Python
```

---

## Key Concepts

- **OOP design starts with nouns (classes) and verbs (methods)** from the requirements.
- **Relationships** determine structure: "is-a" suggests inheritance, "has-a" suggests composition.
- **SOLID principles** guide design decisions but should not be applied dogmatically.
- **Start simple**, then refactor. Premature abstraction is as harmful as no abstraction.
- **Composition** is the safer default. Use inheritance for genuine type hierarchies.
- **Test your classes**. Hard-to-test code is usually poorly designed code.
- **Use Python idioms**. Not every Java pattern translates directly.

---

## Common Mistakes

**1. Over-designing before writing any working code.**

Start with working code, then improve the design. A perfect architecture for the wrong problem helps nobody.

**2. Creating classes that are just containers for functions.**

```python
# This is not OOP — it's a function in a class costume
class StringUtils:
    @staticmethod
    def reverse(s):
        return s[::-1]

# Just use a function
def reverse_string(s):
    return s[::-1]
```

Classes should have state (attributes) and behavior (methods that operate on that state). If there is no state, a plain function is usually better.

**3. Ignoring Python's built-in tools.**

Before creating a custom class, check if Python already has something that works: `dataclasses`, `namedtuple`, `enum`, `collections`. You don't always need to build from scratch.

```python
from dataclasses import dataclass

# Instead of manually writing __init__, __repr__, __eq__:
@dataclass
class Point:
    x: float
    y: float

# Automatically gets __init__, __repr__, __eq__, and more
p = Point(1.0, 2.0)
print(p)  # Point(x=1.0, y=2.0)
```

---

## Exercises

| Exercise | Topic | Description |
|----------|-------|-------------|
| ex48 | Library System | Build a complete library system with `Book`, `Member`, and `Library` classes. Support borrowing (max 3 books per member), returning, searching by title or author, and listing overdue books (assume a 14-day loan period). Use composition throughout. Implement `__repr__` for all classes. |
| ex49 | Shape Hierarchy | Create an abstract `Shape` class with `area()` and `perimeter()`. Implement `Circle`, `Rectangle`, and `Triangle`. Add `__eq__` (compare by area), `__lt__` (compare by area), `__add__` (combine areas into a new shape), and `__repr__`. Create a `ShapeCollection` class with `__len__`, `__getitem__`, `total_area()`, and `largest()`. |
| ex50 | Plugin System | Build a text-processing plugin system. Create a `Plugin` ABC with `name` (property) and `execute(data)`. Implement at least 4 plugins (e.g., uppercase, word count, censor, slug). Create a `PluginManager` that can register, unregister, list, and run plugins individually or as a pipeline. Demonstrate adding a new plugin without modifying the manager. |
