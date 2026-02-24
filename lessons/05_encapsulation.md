# Chapter 5: Encapsulation

## What Is Encapsulation?

**Encapsulation** is the practice of bundling data and the methods that operate on that data together, while controlling access to the internal state. The goal is to protect an object's integrity by preventing outside code from putting it into an invalid state.

Consider a bank account. You should not be able to set the balance to any arbitrary number from outside -- instead, you interact through controlled operations like `deposit()` and `withdraw()` that enforce rules (e.g., no negative balance).

```python
# Without encapsulation -- anyone can break things
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

acc = BankAccount(100)
acc.balance = -999999    # Nothing prevents this!
```

## Public Attributes (The Python Default)

By default, all attributes and methods in Python are **public** -- accessible from anywhere:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice", 30)
print(p.name)      # Accessible
p.age = -5         # No restriction -- but -5 is not a valid age
```

Python takes the philosophy of "we are all consenting adults." There are no strict access controls like `private` or `protected` keywords in Java or C++. Instead, Python uses **conventions** and **name mangling**.

## Convention: Single Underscore `_private`

A single leading underscore signals to other programmers: "this is an internal implementation detail -- don't touch it from outside."

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance    # Convention: treat as internal

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance

acc = BankAccount(100)
acc.deposit(50)
print(acc.get_balance())   # 150

# This still WORKS -- Python does not enforce it
print(acc._balance)        # 150
acc._balance = -999        # Technically possible, but violates the convention
```

The underscore is a **social contract**: "I might change this internal detail without warning. If you depend on it, that is your problem."

## Name Mangling: Double Underscore `__name`

A double leading underscore triggers **name mangling**. Python renames the attribute to include the class name, making it harder (but not impossible) to access from outside:

```python
class Secret:
    def __init__(self):
        self.__hidden = 42

s = Secret()
# print(s.__hidden)          # AttributeError: 'Secret' has no attribute '__hidden'
print(s._Secret__hidden)     # 42 -- still accessible via mangled name
```

Python renames `__hidden` to `_Secret__hidden`. The primary purpose is to prevent **accidental name collisions** in subclasses, not to provide true security:

```python
class Parent:
    def __init__(self):
        self.__value = 10

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__value = 20    # This becomes _Child__value, NOT _Parent__value

c = Child()
print(c._Parent__value)   # 10 -- Parent's __value is preserved
print(c._Child__value)    # 20 -- Child's __value is separate
```

## Properties: The `@property` Decorator

Properties let you define methods that *look like* simple attribute access. This is the Pythonic way to implement getters and setters.

### A basic property (getter only)

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        """Getter: accessed like an attribute, but runs this method."""
        return self._radius

c = Circle(5)
print(c.radius)    # 5 -- looks like attribute access, but calls the method
# c.radius = 10    # AttributeError: can't set attribute (no setter defined)
```

### Adding a setter

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("Radius must be positive")
        self._radius = value

c = Circle(5)
print(c.radius)    # 5

c.radius = 10      # Calls the setter
print(c.radius)    # 10

# c.radius = -3    # ValueError: Radius must be positive
```

The property `radius` provides a clean interface: from the outside, it looks and feels like a simple attribute, but internally it runs validation code.

## Getters and Setters the Pythonic Way

In many languages, you start with getter/setter methods like `get_name()` and `set_name()`. In Python, you start with plain attributes and **only add properties if you need control later**:

### Step 1: Start simple

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Direct attribute access -- simple and clean
p = Person("Alice", 30)
print(p.age)
p.age = 31
```

### Step 2: Add a property only when needed

If you later realize you need validation on `age`, you can switch to a property **without changing any code that uses the class**:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age      # This now triggers the setter!

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Age must be a non-negative integer")
        self._age = value

# External code is UNCHANGED:
p = Person("Alice", 30)
print(p.age)       # 30
p.age = 31         # Works
# p.age = -5       # ValueError: Age must be a non-negative integer
```

This is a major advantage of properties: they let you evolve your class without breaking its interface.

## Validation in Setters

Properties with setters are the Pythonic way to enforce invariants:

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius    # Triggers the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero is not possible")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Temperature(100)
print(t.celsius)       # 100
print(t.fahrenheit)    # 212.0

t.celsius = -40
print(t.fahrenheit)    # -40.0

# t.celsius = -300     # ValueError
```

## Computed Properties

Properties can compute values on the fly, without storing them:

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)

r = Rectangle(5, 3)
print(r.area)        # 15
print(r.perimeter)   # 16

r.width = 10
print(r.area)        # 30 -- automatically recalculated
```

## Key Concepts

- **Encapsulation** controls access to internal state, protecting object integrity.
- Python uses **conventions**, not enforcement:
  - `public_attr` -- free to use from anywhere.
  - `_internal_attr` -- convention: treat as internal, do not access from outside.
  - `__mangled_attr` -- name-mangled to `_ClassName__mangled_attr` to avoid subclass collisions.
- **`@property`** creates a method that behaves like an attribute (getter).
- **`@attr.setter`** adds a setter to a property, enabling validation on assignment.
- Start with plain attributes. Add properties only when you need validation or computed values.
- Properties let you change internal implementation without changing the external interface.

## Common Mistakes

**1. Infinite recursion in properties:**
```python
class Broken:
    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self.value    # Calls itself! Infinite recursion!

    @value.setter
    def value(self, v):
        self.value = v       # Calls itself! Infinite recursion!

# Fix: store the data in a different attribute (e.g., self._value)
class Fixed:
    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, v):
        self._value = v
```

**2. Thinking double underscore means "private":**
```python
class MyClass:
    def __init__(self):
        self.__secret = 42

obj = MyClass()
# __secret is not truly private -- it is just renamed:
print(obj._MyClass__secret)   # 42

# Use single underscore for "private by convention" -- it is clearer and simpler
```

**3. Over-engineering with getters/setters when plain attributes suffice:**
```python
# Unnecessary boilerplate -- do NOT do this in Python
class Point:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, value):
        self._x = value    # No validation, no logic -- just use a plain attribute!

# Do this instead:
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

## Exercises

| Exercise | Description |
|----------|-------------|
| ex17 | Create a `Product` class with `name` (public) and `_price` (internal convention). Add a method `get_price()` that returns the price. |
| ex18 | Create a `Password` class that stores a `__hashed` attribute (name-mangled). Add a `check(self, attempt)` method that compares the attempt. Show that `__hashed` is accessible via the mangled name. |
| ex19 | Create a `Score` class with a `value` property. The setter should clamp the value between 0 and 100 (values below 0 become 0; above 100 become 100). |
| ex20 | Create a `FullName` class that takes `first` and `last` in the constructor. Add a read-only `full_name` property that returns `"first last"`. |
| ex21 | Create a `BankAccount` class with a `balance` property. The setter should reject negative values with a `ValueError`. Add `deposit` and `withdraw` methods that use the property. |
