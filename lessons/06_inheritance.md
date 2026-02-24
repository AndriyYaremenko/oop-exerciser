# Chapter 6: Inheritance

## What Is Inheritance?

**Inheritance** lets you create a new class that is built on top of an existing one. The new class (called the **child**, **subclass**, or **derived class**) automatically gets all the attributes and methods of the original class (called the **parent**, **superclass**, or **base class**), and can add or modify behavior.

Inheritance models an **"is-a"** relationship: a Dog *is an* Animal. A Square *is a* Rectangle.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):     # Dog inherits from Animal
    pass

rex = Dog("Rex")
print(rex.name)        # Rex       -- inherited from Animal
print(rex.speak())     # Rex makes a sound -- inherited method
```

The syntax `class Dog(Animal)` means "Dog inherits from Animal." Dog gets `__init__` and `speak` for free.

## What Gets Inherited

A child class inherits **all** methods and class variables from its parent:

```python
class Vehicle:
    category = "transport"

    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def describe(self):
        return f"{self.brand} going {self.speed} km/h"

class Car(Vehicle):
    pass

class Bicycle(Vehicle):
    pass

c = Car("Toyota", 120)
b = Bicycle("Trek", 25)

print(c.describe())     # Toyota going 120 km/h
print(b.describe())     # Trek going 25 km/h
print(c.category)       # transport
print(isinstance(c, Vehicle))  # True
```

`isinstance(c, Vehicle)` returns `True` because a `Car` is a `Vehicle`.

## `super()` and `super().__init__()`

When a child class defines its own `__init__`, the parent's `__init__` is **not** called automatically. You must call it explicitly using `super()`:

```python
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Canis familiaris")  # Call parent's __init__
        self.breed = breed   # Add new attribute specific to Dog

rex = Dog("Rex", "Labrador")
print(rex.name)      # Rex              -- set by Animal.__init__
print(rex.species)   # Canis familiaris -- set by Animal.__init__
print(rex.breed)     # Labrador         -- set by Dog.__init__
```

`super()` returns a proxy object that delegates method calls to the parent class. `super().__init__(name, "Canis familiaris")` calls `Animal.__init__` with the appropriate arguments.

### What happens without `super()`

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        # Forgot to call super().__init__()!
        self.breed = breed

rex = Dog("Rex", "Labrador")
print(rex.breed)   # Labrador
print(rex.name)    # AttributeError: 'Dog' has no attribute 'name'
```

## Method Overriding

A child class can **override** (replace) a parent's method by defining a method with the same name:

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

animals = [Dog("Rex"), Cat("Whiskers"), Animal("Mystery")]

for animal in animals:
    print(animal.speak())
# Rex says Woof!
# Whiskers says Meow!
# Mystery makes a sound
```

This is **polymorphism** in action: the same method name (`speak`) behaves differently depending on the actual type of the object.

### Extending a method (overriding + calling super)

Sometimes you want to *add to* the parent's behavior rather than completely replacing it:

```python
class Logger:
    def __init__(self):
        self.messages = []

    def log(self, message):
        self.messages.append(message)

class TimestampLogger(Logger):
    def log(self, message):
        from datetime import datetime
        timestamped = f"[{datetime.now():%H:%M:%S}] {message}"
        super().log(timestamped)   # Call parent's log with modified message

logger = TimestampLogger()
logger.log("System started")
print(logger.messages)   # ['[14:30:22] System started']
```

## Building a Class Hierarchy

```python
class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def describe(self):
        return f"{self.__class__.__name__} with area {self.area():.2f}"

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)   # A square is a rectangle with equal sides

shapes = [Rectangle(4, 6), Circle(5), Square(3)]
for shape in shapes:
    print(shape.describe())
# Rectangle with area 24.00
# Circle with area 78.54
# Square with area 9.00
```

## Multiple Inheritance

Python allows a class to inherit from more than one parent:

```python
class Flyer:
    def fly(self):
        return f"{self.name} is flying"

class Swimmer:
    def swim(self):
        return f"{self.name} is swimming"

class Duck(Flyer, Swimmer):
    def __init__(self, name):
        self.name = name

donald = Duck("Donald")
print(donald.fly())    # Donald is flying
print(donald.swim())   # Donald is swimming
```

A `Duck` inherits from both `Flyer` and `Swimmer`, gaining the methods of both.

## Method Resolution Order (MRO)

When multiple parent classes define the same method, Python needs to decide which one to use. The **Method Resolution Order** determines this lookup sequence:

```python
class A:
    def greet(self):
        return "Hello from A"

class B(A):
    def greet(self):
        return "Hello from B"

class C(A):
    def greet(self):
        return "Hello from C"

class D(B, C):
    pass

d = D()
print(d.greet())     # Hello from B

# Check the MRO:
print(D.__mro__)
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
```

Python uses the **C3 linearization** algorithm. For `D(B, C)`, the order is: D -> B -> C -> A -> object. Python checks each class in this order and uses the first match it finds.

You can also use `D.mro()` (returns a list) or `help(D)` to see the MRO.

## The Diamond Problem

The **diamond problem** occurs when a class inherits from two classes that share a common ancestor:

```
      A
     / \
    B   C
     \ /
      D
```

```python
class A:
    def __init__(self):
        print("A.__init__")
        self.value = "A"

class B(A):
    def __init__(self):
        print("B.__init__")
        super().__init__()
        self.value = "B"

class C(A):
    def __init__(self):
        print("C.__init__")
        super().__init__()
        self.value = "C"

class D(B, C):
    def __init__(self):
        print("D.__init__")
        super().__init__()

d = D()
# Output:
# D.__init__
# B.__init__
# C.__init__
# A.__init__
```

Thanks to the MRO and `super()`, each `__init__` is called exactly **once**, even though A is an ancestor of both B and C. Without `super()`, A's `__init__` could be called twice, which is the bug the diamond problem describes.

The key insight: `super()` does not always call the *parent* class -- it calls the *next class in the MRO*. In B, `super().__init__()` calls C's `__init__`, not A's, because C comes after B in D's MRO.

## `isinstance()` and `issubclass()`

```python
class Animal:
    pass

class Dog(Animal):
    pass

class Cat(Animal):
    pass

rex = Dog()

print(isinstance(rex, Dog))       # True
print(isinstance(rex, Animal))    # True  -- Dog is-a Animal
print(isinstance(rex, Cat))       # False

print(issubclass(Dog, Animal))    # True
print(issubclass(Dog, Dog))       # True  -- a class is a subclass of itself
print(issubclass(Animal, Dog))    # False
```

## When Inheritance Is Appropriate

Inheritance is appropriate when there is a genuine **"is-a"** relationship:

- A `Dog` is an `Animal` -- good.
- A `Square` is a `Rectangle` -- good (mathematically, at least).
- A `Car` is an `Engine` -- bad! A car *has* an engine (use composition instead).

### Prefer composition over inheritance when:

```python
# BAD: Stack is not a list -- it should not expose all list methods
class Stack(list):
    pass  # Users can call .insert(), .sort(), etc. -- not stack behavior!

# GOOD: Stack uses a list internally (composition)
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def is_empty(self):
        return len(self._items) == 0
```

**Guideline**: Inherit to specialize behavior. Compose to reuse functionality.

## Key Concepts

- **Inheritance** creates a child class that automatically gets all attributes and methods of the parent.
- Syntax: `class Child(Parent)` creates the relationship.
- **`super()`** returns a proxy that delegates to the parent (technically, the next class in the MRO).
- Always call `super().__init__()` in the child's `__init__` if the parent has one.
- **Method overriding**: defining a method in the child with the same name replaces the parent's version.
- **Multiple inheritance**: a class can inherit from several parents with `class D(B, C)`.
- **MRO** (Method Resolution Order): the order Python searches through parent classes. Check with `ClassName.__mro__`.
- The **diamond problem** is solved by the MRO and `super()`, ensuring each class is initialized once.
- Use inheritance for **"is-a"** relationships. Use **composition** for "has-a" relationships.

## Common Mistakes

**1. Forgetting to call `super().__init__()`:**
```python
class Parent:
    def __init__(self):
        self.x = 10

class Child(Parent):
    def __init__(self):
        self.y = 20
        # Forgot super().__init__()!

c = Child()
print(c.y)   # 20
print(c.x)   # AttributeError: 'Child' has no attribute 'x'
```

**2. Wrong argument passing with `super()`:**
```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__()   # TypeError: missing 'name' argument!
        # Fix:
        # super().__init__(name)
```

**3. Inheriting when composition is more appropriate:**
```python
# If you find yourself overriding most of the parent's methods or the
# relationship does not pass the "is-a" test, use composition instead.

# BAD
class DatabaseConnection(dict):   # A DB connection is NOT a dictionary
    pass

# GOOD
class DatabaseConnection:
    def __init__(self):
        self._cache = {}           # Uses a dict internally (composition)
```

## Exercises

| Exercise | Description |
|----------|-------------|
| ex22 | Create an `Animal` class with `name` and a `speak()` method. Create `Dog` and `Cat` subclasses that override `speak()` to return breed-appropriate sounds. |
| ex23 | Create a `Shape` base class with an `area()` method that raises `NotImplementedError`. Create `Rectangle` and `Triangle` subclasses that implement `area()`. |
| ex24 | Create an `Employee` class with `name` and `salary`. Create a `Manager` subclass that adds a `department` attribute using `super().__init__()`. |
| ex25 | Create classes `A`, `B(A)`, `C(A)`, and `D(B, C)`. Print the MRO of `D` and verify the order. |
| ex26 | Create a `Printable` mixin with a `to_string()` method and a `Saveable` mixin with a `save()` method. Create a `Document` class that inherits from both and adds a `title` attribute. |
