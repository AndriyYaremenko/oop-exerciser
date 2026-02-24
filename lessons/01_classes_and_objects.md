# Chapter 1: Classes and Objects

## What Is a Class?

A **class** is a blueprint for creating objects. Think of it like an architectural blueprint for a house: the blueprint itself is not a house, but it describes exactly how to build one. From a single blueprint, you can build many houses -- each one a separate, independent structure that follows the same design.

In Python, a class defines what data an object holds and what actions it can perform.

```python
class Dog:
    pass
```

The `class` keyword creates a new class. The name `Dog` follows Python's convention of **CamelCase** (capitalize each word, no underscores). The `pass` statement is a placeholder meaning "this class has no content yet" -- it keeps the code syntactically valid.

## What Is an Object (Instance)?

An **object** (also called an **instance**) is a concrete thing built from a class blueprint. Creating an object from a class is called **instantiation**.

```python
class Dog:
    pass

# Instantiation: calling the class like a function creates a new object
my_dog = Dog()
your_dog = Dog()
```

`my_dog` and `your_dog` are two separate objects -- two different houses built from the same blueprint. They are independent of each other.

## Instantiation

You create an instance by calling the class name with parentheses, just like calling a function:

```python
class Car:
    pass

car1 = Car()    # Create first Car object
car2 = Car()    # Create second Car object
car3 = Car()    # Create third Car object
```

Each call to `Car()` allocates a new object in memory and returns a reference to it.

## Inspecting Types: `type()` and `isinstance()`

Python provides two built-in functions to check what kind of object you have.

### `type()` -- returns the exact class

```python
class Cat:
    pass

whiskers = Cat()

print(type(whiskers))        # <class '__main__.Cat'>
print(type(whiskers) == Cat) # True
print(type(42))              # <class 'int'>
print(type("hello"))         # <class 'str'>
```

Every value in Python is an object. Integers, strings, lists -- they are all instances of their respective classes.

### `isinstance()` -- checks if an object belongs to a class

```python
class Animal:
    pass

class Dog(Animal):
    pass

rex = Dog()

print(isinstance(rex, Dog))    # True
print(isinstance(rex, Animal)) # True (Dog is a kind of Animal)
print(isinstance(rex, str))    # False
```

`isinstance()` is generally preferred over `type()` checks because it also works with inheritance (covered in Chapter 6).

## Identity vs Equality: `is` vs `==`

These are two fundamentally different questions:

- **`is`** asks: "Are these the exact same object in memory?"
- **`==`** asks: "Do these objects have the same value?"

```python
class Box:
    pass

a = Box()
b = Box()
c = a       # c points to the SAME object as a

# Identity checks
print(a is c)    # True  -- same object
print(a is b)    # False -- different objects

# With integers (Python caches small integers)
x = 1000
y = 1000
print(x == y)    # True  -- same value
print(x is y)    # May be False -- different objects with same value
```

A helpful analogy: two identical-looking houses are **equal** (`==`), but they are not the **same** house (`is`). If you repaint one, the other does not change.

```python
# id() shows an object's unique memory address
a = Box()
b = Box()
print(id(a))    # e.g., 140234866591024
print(id(b))    # e.g., 140234866591088 (different!)

c = a
print(id(c))    # Same as id(a) -- they reference the same object
```

## Classes Are Objects Too

In Python, everything is an object -- including classes themselves:

```python
class Dog:
    pass

print(type(Dog))      # <class 'type'>
print(isinstance(Dog, type))  # True
```

The class `Dog` is an instance of the metaclass `type`. You do not need to understand metaclasses now, but knowing that classes are objects helps explain why you can assign them to variables and pass them around:

```python
class Dog:
    pass

my_class = Dog          # No parentheses -- we're referencing the class itself
my_instance = my_class()  # Same as Dog()
print(type(my_instance))  # <class '__main__.Dog'>
```

## Key Concepts

- A **class** is a blueprint that defines the structure and behavior of objects.
- An **object** (or **instance**) is a concrete entity created from a class.
- Use `ClassName()` to **instantiate** (create) an object.
- `type(obj)` returns the exact class of an object.
- `isinstance(obj, ClassName)` checks if an object is an instance of a class (or its subclasses).
- `is` checks **identity** (same object in memory); `==` checks **equality** (same value).
- Every value in Python is an object, including numbers, strings, and classes themselves.

## Common Mistakes

**1. Forgetting parentheses when instantiating:**
```python
class Dog:
    pass

d = Dog    # This assigns the CLASS itself, not an instance!
d = Dog()  # This creates an instance -- note the parentheses
```

**2. Confusing `is` with `==`:**
```python
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)   # True -- same contents
print(a is b)   # False -- different list objects

# Use == for value comparison. Reserve 'is' for None checks:
if a is None:
    print("a is None")
```

**3. Assuming two instances are the same object:**
```python
class Cat:
    pass

c1 = Cat()
c2 = Cat()
print(c1 is c2)   # False -- every call to Cat() creates a NEW object
```

## Exercises

| Exercise | Description |
|----------|-------------|
| ex01 | Define an empty class called `Bicycle` and create two instances of it. |
| ex02 | Create a class `Fruit`. Instantiate it, and use `type()` to verify the instance's type. |
| ex03 | Create two instances of a class. Prove they are different objects using `is` and `id()`. |
| ex04 | Create a class `Vehicle`. Create an instance and verify with `isinstance()` that it is a `Vehicle` and also an `object`. |
