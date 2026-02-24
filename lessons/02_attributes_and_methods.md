# Chapter 2: Attributes and Methods

## What Are Attributes?

An **attribute** is a piece of data attached to an object. If a class is a blueprint for a house, attributes are the properties of each house: its color, number of rooms, and address.

In Python, you can attach attributes to any object using dot notation:

```python
class Dog:
    pass

rex = Dog()
rex.name = "Rex"
rex.age = 4

print(rex.name)   # Rex
print(rex.age)    # 4
```

Each instance has its own independent set of attributes:

```python
fido = Dog()
fido.name = "Fido"
fido.age = 2

print(rex.name)    # Rex   -- unchanged
print(fido.name)   # Fido  -- separate object, separate data
```

## Instance Attributes

Attributes set on a specific object are called **instance attributes**. They belong to that one object, not to the class or other instances.

```python
class Point:
    pass

p1 = Point()
p1.x = 3
p1.y = 7

p2 = Point()
p2.x = -1
p2.y = 5

# Each point has its own x and y
print(p1.x, p1.y)   # 3 7
print(p2.x, p2.y)   # -1 5
```

You can inspect an object's attributes with `__dict__`:

```python
print(p1.__dict__)   # {'x': 3, 'y': 7}
```

## What Are Methods?

A **method** is a function defined inside a class. Methods define what an object can *do*.

```python
class Dog:
    def bark(self):
        return "Woof!"

rex = Dog()
print(rex.bark())   # Woof!
```

## The `self` Parameter

Every method's first parameter is `self`. This is the crucial mechanism that connects a method to the specific object that called it.

When you write `rex.bark()`, Python translates this into `Dog.bark(rex)` behind the scenes. The object before the dot gets passed as the first argument:

```python
class Dog:
    def bark(self):
        return "Woof!"

rex = Dog()

# These two calls are equivalent:
print(rex.bark())        # Woof!
print(Dog.bark(rex))     # Woof!
```

### Why `self` is needed

Without `self`, a method would have no way to know *which* object it is working with:

```python
class Dog:
    def introduce(self):
        return f"I am {self.name}, age {self.age}"

rex = Dog()
rex.name = "Rex"
rex.age = 4

fido = Dog()
fido.name = "Fido"
fido.age = 2

print(rex.introduce())    # I am Rex, age 4
print(fido.introduce())   # I am Fido, age 2
```

`self` refers to whichever object called the method. When `rex.introduce()` runs, `self` is `rex`. When `fido.introduce()` runs, `self` is `fido`.

## Methods That Modify State

Methods can read *and* change the object's attributes:

```python
class Counter:
    def reset(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def get_count(self):
        return self.count

c = Counter()
c.reset()
c.increment()
c.increment()
c.increment()
print(c.get_count())   # 3
```

## Method Parameters Beyond `self`

Methods can accept additional parameters after `self`, just like regular functions:

```python
class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

calc = Calculator()
print(calc.add(3, 5))       # 8
print(calc.multiply(4, 7))  # 28
```

Methods that modify the object typically take parameters to specify *how* to change:

```python
class BankAccount:
    def set_balance(self, amount):
        self.balance = amount

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def get_balance(self):
        return self.balance

acc = BankAccount()
acc.set_balance(100)
acc.deposit(50)
acc.withdraw(30)
print(acc.get_balance())   # 120
```

## Return Values from Methods

Methods can return values just like functions. A method that returns nothing implicitly returns `None`:

```python
class Rectangle:
    def set_dimensions(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

r = Rectangle()
r.set_dimensions(5, 3)

print(r.area())        # 15
print(r.perimeter())   # 16
print(r.is_square())   # False
```

## Methods Calling Other Methods

Methods can call other methods on the same object using `self`:

```python
class Circle:
    def set_radius(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def describe(self):
        return f"Circle with radius {self.radius} and area {self.area():.2f}"

c = Circle()
c.set_radius(5)
print(c.describe())   # Circle with radius 5 and area 78.54
```

## Key Concepts

- **Attributes** are data attached to an object, accessed with dot notation (`obj.name`).
- **Instance attributes** belong to a specific object and are independent across instances.
- **Methods** are functions defined inside a class that operate on instances.
- **`self`** is always the first parameter of a method -- it refers to the object calling the method.
- Python translates `obj.method()` into `ClassName.method(obj)` automatically.
- Methods can accept additional parameters, return values, and call other methods via `self`.
- `obj.__dict__` shows all instance attributes as a dictionary.

## Common Mistakes

**1. Forgetting `self` in the method definition:**
```python
class Dog:
    def bark():          # Missing self!
        return "Woof!"

rex = Dog()
rex.bark()   # TypeError: bark() takes 0 positional arguments but 1 was given
```
Python passes the instance as the first argument automatically. If `self` is missing, the argument count does not match.

**2. Forgetting `self.` when accessing attributes inside methods:**
```python
class Dog:
    def set_name(self, name):
        name = name          # This does nothing useful! Assigns parameter to itself

    def set_name_correct(self, name):
        self.name = name     # This stores it on the object
```

**3. Accessing an attribute that was never set:**
```python
class Dog:
    def get_name(self):
        return self.name

rex = Dog()
rex.get_name()   # AttributeError: 'Dog' object has no attribute 'name'
```
This is why constructors (Chapter 3) are important -- they guarantee attributes exist.

## Exercises

| Exercise | Description |
|----------|-------------|
| ex05 | Create a `Person` class with a method `greet(self)` that returns `"Hello, I am <name>"`. Set the `name` attribute manually before calling the method. |
| ex06 | Create a `TemperatureConverter` class with methods `celsius_to_fahrenheit(self, c)` and `fahrenheit_to_celsius(self, f)` that return the converted values. |
| ex07 | Create a `StringHelper` class with a method `shout(self, text)` that returns the text in uppercase followed by three exclamation marks. |
| ex08 | Create a `Accumulator` class with methods `add(self, value)` and `total(self)`. The `add` method should add a value to a running total and `total` should return it. Initialize the running total attribute manually before using. |
