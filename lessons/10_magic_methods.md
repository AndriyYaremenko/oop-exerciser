# Chapter 10: Magic/Dunder Methods

## What Are Dunder Methods?

Dunder methods (short for "double underscore") are special methods in Python that start and end with `__`. They let your custom objects integrate with Python's built-in syntax and functions.

When you write `len(my_list)`, Python actually calls `my_list.__len__()`. When you write `a + b`, Python calls `a.__add__(b)`. Dunder methods are the hooks that let your own classes participate in this system.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2       # Calls p1.__add__(p2)
print(p3)           # Calls p3.__repr__() -> Point(4, 6)
```

You never call dunder methods directly (e.g., you don't write `p1.__add__(p2)`). You use the syntax they enable (`p1 + p2`), and Python calls them for you.

---

## __str__ vs __repr__

These two methods control how your object is displayed as text. They serve different audiences.

- **`__repr__`**: For developers. Should be unambiguous. Ideally, it returns a string that could recreate the object.
- **`__str__`**: For end users. Should be readable and friendly.

```python
from datetime import datetime

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price})"

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

p = Product("Widget", 9.99)

print(repr(p))  # Product(name='Widget', price=9.99)  <- for debugging
print(str(p))   # Widget - $9.99                       <- for display
print(p)        # Widget - $9.99  (print uses __str__)
```

### How Python chooses which to call:

| Context | Method Called |
|---------|-------------|
| `print(obj)` | `__str__`, falls back to `__repr__` |
| `repr(obj)` | `__repr__` |
| `f"{obj}"` | `__str__`, falls back to `__repr__` |
| `f"{obj!r}"` | `__repr__` |
| Interactive console | `__repr__` |
| Inside a list: `print([obj])` | `__repr__` for each element |

**Rule of thumb**: Always implement `__repr__`. Implement `__str__` only if you need a user-friendly format that differs from `__repr__`.

If only `__repr__` is defined, Python uses it everywhere (including `print()`).

---

## Equality: __eq__ and __hash__

By default, two objects are equal only if they are the *same object* in memory. To make objects equal based on their values, implement `__eq__`.

```python
class Coordinate:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    def __eq__(self, other):
        if not isinstance(other, Coordinate):
            return NotImplemented
        return self.lat == other.lat and self.lon == other.lon

    def __repr__(self):
        return f"Coordinate({self.lat}, {self.lon})"

a = Coordinate(40.7, -74.0)
b = Coordinate(40.7, -74.0)
c = Coordinate(51.5, -0.1)

print(a == b)  # True  (same values)
print(a == c)  # False (different values)
print(a is b)  # False (different objects in memory)
```

### Why return NotImplemented?

When `__eq__` receives an object it does not know how to compare, return `NotImplemented` (not `False`). This tells Python to try the *other* object's `__eq__` method. This is how `Coordinate(1, 2) == "hello"` correctly returns `False` without your class needing to handle strings.

### __hash__ and dictionaries

If you define `__eq__`, Python sets `__hash__` to `None`, making instances unhashable (you cannot use them in sets or as dict keys). If you need that, define `__hash__` too.

```python
class Coordinate:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    def __eq__(self, other):
        if not isinstance(other, Coordinate):
            return NotImplemented
        return self.lat == other.lat and self.lon == other.lon

    def __hash__(self):
        return hash((self.lat, self.lon))

# Now you can use Coordinates in sets and as dict keys
locations = {Coordinate(40.7, -74.0): "New York", Coordinate(51.5, -0.1): "London"}
print(locations[Coordinate(40.7, -74.0)])  # New York
```

**Critical rule**: Objects that compare equal *must* have the same hash. If `a == b`, then `hash(a) == hash(b)` must be true.

---

## Comparison: __lt__, __le__, __gt__, __ge__

These methods enable the `<`, `<=`, `>`, `>=` operators.

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __lt__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius < other.celsius

    def __le__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius <= other.celsius

    def __gt__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius > other.celsius

    def __ge__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius >= other.celsius

    def __eq__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius == other.celsius

    def __repr__(self):
        return f"Temperature({self.celsius}C)"

temps = [Temperature(100), Temperature(0), Temperature(37)]
print(sorted(temps))  # [Temperature(0C), Temperature(37C), Temperature(100C)]
```

### functools.total_ordering: The Shortcut

Writing all four comparison methods is tedious. `functools.total_ordering` lets you define just `__eq__` and one of `__lt__`, `__le__`, `__gt__`, `__ge__`, and it fills in the rest.

```python
from functools import total_ordering

@total_ordering
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __eq__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius == other.celsius

    def __lt__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius < other.celsius

    def __repr__(self):
        return f"Temperature({self.celsius}C)"

# All comparisons work with just __eq__ and __lt__ defined
t1 = Temperature(20)
t2 = Temperature(30)
print(t1 < t2)   # True
print(t1 >= t2)   # False  (auto-generated)
print(t1 <= t2)   # True   (auto-generated)
```

---

## Arithmetic: __add__, __sub__, __mul__

These methods let you use `+`, `-`, `*` with your objects.

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        return self.__mul__(scalar)  # Handles: 3 * vector

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)

print(v1 + v2)     # Vector(4, 6)
print(v2 - v1)     # Vector(2, 2)
print(v1 * 3)      # Vector(3, 6)
print(3 * v1)      # Vector(3, 6) — uses __rmul__
```

### The __r*__ methods

When Python evaluates `3 * v1`, it first tries `int.__mul__(3, v1)`, which returns `NotImplemented`. Python then tries `v1.__rmul__(3)` as a fallback. That is what the `__r*__` ("reflected") variants are for.

---

## Container Protocol: __len__, __getitem__, __contains__

These methods make your object behave like a collection.

```python
class Deck:
    SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
    RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

    def __init__(self):
        self.cards = [
            f"{rank} of {suit}"
            for suit in self.SUITS
            for rank in self.RANKS
        ]

    def __len__(self):
        return len(self.cards)

    def __getitem__(self, index):
        return self.cards[index]

    def __contains__(self, card):
        return card in self.cards

    def __repr__(self):
        return f"Deck({len(self)} cards)"

deck = Deck()
print(len(deck))               # 52
print(deck[0])                 # 2 of Hearts
print(deck[-1])                # A of Spades
print("A of Spades" in deck)   # True

# __getitem__ also enables iteration and slicing for free!
for card in deck[:3]:
    print(card)
# 2 of Hearts
# 3 of Hearts
# 4 of Hearts
```

### What each method enables:

| Method | Enables |
|--------|---------|
| `__len__` | `len(obj)`, truthiness checks |
| `__getitem__` | `obj[key]`, iteration, slicing |
| `__setitem__` | `obj[key] = value` |
| `__delitem__` | `del obj[key]` |
| `__contains__` | `item in obj` |
| `__iter__` | `for item in obj` (preferred over `__getitem__` for iteration) |

---

## When to Implement Each

Not every class needs dunder methods. Here is a practical guide:

| Method | Implement When... |
|--------|-------------------|
| `__repr__` | Always. Every class benefits from a useful representation. |
| `__str__` | When you need user-friendly output different from `__repr__`. |
| `__eq__` | When objects should be compared by value, not identity. |
| `__hash__` | When you need `__eq__` AND the object must work in sets/dicts. |
| `__lt__` (+ `total_ordering`) | When objects have a natural ordering (dates, scores, versions). |
| `__add__`, `__mul__`, etc. | When your object represents a mathematical concept (vectors, money, matrices). |
| `__len__`, `__getitem__` | When your object is a collection of items. |

---

## The Data Model Concept

Python's **data model** is the framework of dunder methods that defines how objects interact with the language. When you implement dunder methods, you are plugging your class into this framework.

This is what makes Python feel consistent. `len()` works on lists, strings, dicts, and your custom classes — all through the same mechanism. `for` loops, `in` checks, `+` operators, `print()` — they all use the data model.

```python
class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount}, {self.currency!r})"

    def __str__(self):
        return f"${self.amount:.2f} {self.currency}"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError(f"Cannot add {self.currency} and {other.currency}")
        return Money(self.amount + other.amount, self.currency)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError(f"Cannot compare {self.currency} and {other.currency}")
        return self.amount < other.amount

    def __bool__(self):
        return self.amount != 0

# Now Money integrates seamlessly with Python
price = Money(19.99)
tax = Money(1.60)
total = price + tax          # __add__
print(total)                 # __str__ -> $21.59 USD
print(price < total)         # __lt__ -> True
print(repr(total))           # __repr__ -> Money(21.59, 'USD')
print(bool(Money(0)))        # __bool__ -> False
```

This `Money` class behaves like a built-in type. That is the power of the data model.

---

## Key Concepts

- **Dunder methods** are Python's hooks for integrating custom classes with built-in syntax and functions.
- **`__repr__`** is for developers (debugging); **`__str__`** is for users (display). Always implement `__repr__`.
- **`__eq__`** enables value-based equality. If you also need sets/dicts, implement `__hash__` too. Equal objects must have equal hashes.
- **`functools.total_ordering`** lets you define `__eq__` + one comparison and generates the rest.
- **Arithmetic dunders** (`__add__`, `__mul__`, etc.) let your objects use `+`, `*` syntax. Implement `__r*__` variants for reversed operand support.
- **Container dunders** (`__len__`, `__getitem__`, `__contains__`) make your objects work like collections.
- Return **`NotImplemented`** (not `False` or an exception) when a dunder receives a type it cannot handle.
- The **Python data model** is the system of dunder methods that makes all of this work consistently.

---

## Common Mistakes

**1. Confusing __str__ and __repr__, or implementing only __str__.**

```python
class Item:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

items = [Item("apple"), Item("banana")]
print(items)  # [<__main__.Item object at 0x...>, ...] — __repr__ is missing!
```

Fix: Implement `__repr__` first. Lists use `__repr__` for their elements, not `__str__`.

**2. Implementing __eq__ without __hash__, then using objects in a set.**

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

points = {Point(1, 2)}  # TypeError: unhashable type: 'Point'
```

Fix: Either add `__hash__` or accept that your objects cannot be used in sets/dicts.

**3. Mutating objects that are used as dict keys or set members.**

```python
class BadKey:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        return self.value == other.value

    def __hash__(self):
        return hash(self.value)

k = BadKey(10)
d = {k: "hello"}
k.value = 20          # Mutation changes the hash!
print(d[BadKey(10)])   # KeyError — the original key is "lost"
```

Fix: Only make immutable objects hashable. If a class is used in sets/dicts, do not mutate the attributes used in `__eq__` and `__hash__`.

---

## Exercises

| Exercise | Topic | Description |
|----------|-------|-------------|
| ex39 | __str__ and __repr__ | Create a `Book` class with title, author, and pages. Implement `__repr__` to return `Book('Title', 'Author', pages)` and `__str__` to return `'Title' by Author`. Verify both work correctly in different contexts (print, repr, f-strings, inside lists). |
| ex40 | __eq__ and __hash__ | Create a `Color` class with r, g, b attributes (0-255). Implement `__eq__` and `__hash__` so that two Colors with the same RGB values are equal and can be used as dict keys. Create a set of colors and verify duplicates are eliminated. |
| ex41 | Comparison and Sorting | Create a `Student` class with name and gpa. Use `@total_ordering` to make students sortable by GPA. Create a list of students and sort them. Also implement `__repr__` so the sorted output is readable. |
| ex42 | Arithmetic Operators | Create a `Fraction` class with numerator and denominator. Implement `__add__`, `__sub__`, `__mul__`, `__eq__`, and `__repr__`. Fractions should be stored in reduced form (use `math.gcd`). Verify that `Fraction(1, 2) + Fraction(1, 3)` equals `Fraction(5, 6)`. |
| ex43 | Container Protocol | Create a `UniqueList` class that acts like a list but prevents duplicate values. Implement `__len__`, `__getitem__`, `__contains__`, `__repr__`, and an `append` method that silently ignores duplicates. Demonstrate that `for`, `in`, `len`, and indexing all work. |
