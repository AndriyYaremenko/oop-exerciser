# Chapter 3: Constructors

## The Problem Constructors Solve

In Chapter 2, we set attributes manually after creating an object:

```python
class Dog:
    pass

rex = Dog()
rex.name = "Rex"      # Easy to forget this step
rex.age = 4
```

This is fragile. If you call a method before setting the attribute, you get an error. There is no guarantee that an object starts in a valid state. Constructors solve this problem.

## The `__init__` Method

`__init__` is a special method (called a **dunder method** -- short for "double underscore") that Python calls automatically every time you create a new instance. It initializes the object's state.

```python
class Dog:
    def __init__(self):
        self.name = "Unknown"
        self.age = 0

rex = Dog()
print(rex.name)   # Unknown
print(rex.age)    # 0
```

You never call `__init__` directly. Python calls it for you when you write `Dog()`.

## Passing Arguments to `__init__`

Like any method, `__init__` can accept parameters beyond `self`:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

rex = Dog("Rex", 4)
fido = Dog("Fido", 2)

print(rex.name)    # Rex
print(fido.age)    # 2
```

The arguments you pass to `Dog(...)` are forwarded to `__init__`. The flow is:

1. Python creates a new, empty `Dog` object.
2. Python calls `__init__(new_object, "Rex", 4)`.
3. Inside `__init__`, `self.name = name` stores `"Rex"` on the object.
4. The fully initialized object is returned and assigned to `rex`.

## `self` in `__init__`

`self` in `__init__` works exactly like `self` in any other method -- it refers to the specific instance being created:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_from_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

p = Point(3, 4)
print(p.distance_from_origin())   # 5.0
```

The attributes set in `__init__` are immediately available to all other methods.

## Default Parameter Values

You can give `__init__` parameters default values, making some arguments optional:

```python
class Dog:
    def __init__(self, name, age=0, breed="Mixed"):
        self.name = name
        self.age = age
        self.breed = breed

dog1 = Dog("Rex", 4, "Labrador")
dog2 = Dog("Fido", 2)            # breed defaults to "Mixed"
dog3 = Dog("Buddy")               # age=0, breed="Mixed"

print(dog2.breed)   # Mixed
print(dog3.age)     # 0
```

Required parameters (no default) must come before optional parameters (with default).

## Setting Initial State

Constructors are the right place to establish all of an object's initial attributes, even those not derived from parameters:

```python
class ShoppingCart:
    def __init__(self, owner):
        self.owner = owner
        self.items = []          # Always starts empty
        self.is_checked_out = False

    def add_item(self, item):
        self.items.append(item)

    def item_count(self):
        return len(self.items)

cart = ShoppingCart("Alice")
cart.add_item("Bread")
cart.add_item("Milk")
print(cart.item_count())   # 2
```

Every `ShoppingCart` starts with an empty `items` list and `is_checked_out` set to `False`, regardless of who the owner is.

## Input Validation in Constructors

Constructors are the natural place to ensure objects are created in a valid state:

```python
class Age:
    def __init__(self, years):
        if not isinstance(years, int):
            raise TypeError("Age must be an integer")
        if years < 0:
            raise ValueError("Age cannot be negative")
        if years > 150:
            raise ValueError("Age cannot exceed 150")
        self.years = years

a = Age(25)       # Fine
# b = Age(-5)     # ValueError: Age cannot be negative
# c = Age("old")  # TypeError: Age must be an integer
```

By validating in `__init__`, you guarantee that *every* instance of the class holds valid data from the moment it is created.

```python
class Temperature:
    def __init__(self, celsius):
        if celsius < -273.15:
            raise ValueError("Temperature cannot be below absolute zero (-273.15 C)")
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

t = Temperature(100)
print(t.to_fahrenheit())   # 212.0

# Temperature(-300)  # ValueError: Temperature cannot be below absolute zero
```

## Alternative Constructors with `@classmethod`

Sometimes you want multiple ways to create an object. Python's `@classmethod` decorator creates methods that receive the **class** as their first argument (conventionally named `cls`) instead of an instance:

```python
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        """Create a Date from a string like '2025-12-31'."""
        year, month, day = map(int, date_string.split("-"))
        return cls(year, month, day)

    @classmethod
    def today(cls):
        """Create a Date representing today."""
        import datetime
        t = datetime.date.today()
        return cls(t.year, t.month, t.day)

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"

# Standard constructor
d1 = Date(2025, 6, 15)

# Alternative constructors
d2 = Date.from_string("2025-12-31")
d3 = Date.today()

print(d1)   # Date(2025, 6, 15)
print(d2)   # Date(2025, 12, 31)
```

The key insight: `cls(year, month, day)` calls `__init__` internally, so validation still runs. Alternative constructors just provide different *input formats*, not different initialization logic.

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side):
        """Create a square (a rectangle with equal sides)."""
        return cls(side, side)

    def area(self):
        return self.width * self.height

r = Rectangle(4, 6)
s = Rectangle.square(5)

print(r.area())   # 24
print(s.area())   # 25
```

## Key Concepts

- `__init__` is called automatically when an object is created -- it initializes the object's state.
- Arguments passed to `ClassName(...)` are forwarded to `__init__` after `self`.
- Always set **all** instance attributes in `__init__`, even if some are not derived from parameters.
- Use **default parameter values** to make some arguments optional.
- Validate input in `__init__` to ensure objects always start in a valid state.
- Use `@classmethod` to define **alternative constructors** that provide different ways to create instances.
- `cls` in a classmethod refers to the class itself; `cls(...)` calls `__init__` to create an instance.

## Common Mistakes

**1. Returning a value from `__init__`:**
```python
class Dog:
    def __init__(self, name):
        self.name = name
        return self       # TypeError! __init__ must return None

# __init__ initializes an already-created object. It does not create or return it.
```

**2. Mutable default arguments (a classic Python trap):**
```python
class ShoppingCart:
    def __init__(self, items=[]):   # DANGER: shared list across all instances!
        self.items = items

c1 = ShoppingCart()
c1.items.append("Bread")

c2 = ShoppingCart()
print(c2.items)   # ['Bread'] -- c2 shares the same list as c1!

# Fix: use None as default, create a new list inside __init__
class ShoppingCart:
    def __init__(self, items=None):
        self.items = items if items is not None else []
```

**3. Forgetting `self.` when storing attributes:**
```python
class Dog:
    def __init__(self, name):
        name = name     # This just reassigns the local parameter to itself!
        # Should be: self.name = name

d = Dog("Rex")
print(d.name)   # AttributeError: 'Dog' object has no attribute 'name'
```

## Exercises

| Exercise | Description |
|----------|-------------|
| ex09 | Create a `Book` class whose `__init__` takes `title` and `author`, and stores them as instance attributes. |
| ex10 | Create a `Circle` class whose `__init__` takes `radius` with a default of `1`. Add an `area()` method. |
| ex11 | Create a `Student` class whose `__init__` takes `name` and validates that it is a non-empty string (raise `ValueError` otherwise). Also initialize an empty list of `grades`. |
| ex12 | Create a `Color` class with `__init__` taking `r`, `g`, `b` (integers 0-255). Add a `@classmethod` called `from_hex` that accepts a hex string like `"#FF8800"` and returns a `Color` instance. |
