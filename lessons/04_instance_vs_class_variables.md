# Chapter 4: Instance vs Class Variables

## Two Kinds of Attributes

Python objects can have attributes at two levels:

- **Instance variables**: stored on each individual object, unique per instance.
- **Class variables**: stored on the class itself, shared by all instances.

Understanding the difference is essential to avoid subtle bugs.

## Class Variables (Shared State)

A class variable is defined directly inside the class body, outside of any method:

```python
class Dog:
    species = "Canis familiaris"    # Class variable

    def __init__(self, name):
        self.name = name            # Instance variable

rex = Dog("Rex")
fido = Dog("Fido")

print(rex.species)    # Canis familiaris
print(fido.species)   # Canis familiaris
print(Dog.species)    # Canis familiaris
```

All three -- `rex`, `fido`, and `Dog` itself -- access the same `species` value. It exists in one place: the class.

## Instance Variables (Per-Object State)

Instance variables are set on `self`, typically in `__init__`. Each object gets its own copy:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name    # Instance variable
        self.age = age      # Instance variable

rex = Dog("Rex", 4)
fido = Dog("Fido", 2)

print(rex.name)    # Rex
print(fido.name)   # Fido  -- each object has its own name
```

## How Python Looks Up Attributes

When you access `obj.attribute`, Python follows this lookup order:

1. Check the **instance's** `__dict__` (instance variables).
2. If not found, check the **class's** `__dict__` (class variables).
3. If not found, check parent classes (inheritance, covered in Chapter 6).
4. If still not found, raise `AttributeError`.

```python
class Dog:
    species = "Canis familiaris"

    def __init__(self, name):
        self.name = name

rex = Dog("Rex")

# Instance dict has 'name' but not 'species'
print(rex.__dict__)    # {'name': 'Rex'}

# Class dict has 'species'
print(Dog.__dict__)    # {'species': 'Canis familiaris', '__init__': ..., ...}

# rex.species works because Python falls back to the class
print(rex.species)     # Canis familiaris
```

## Shadowing Class Variables

When you assign an attribute to an instance that has the same name as a class variable, you create an **instance variable that shadows** the class variable:

```python
class Dog:
    tricks = []    # Class variable (shared!)

    def __init__(self, name):
        self.name = name

rex = Dog("Rex")
fido = Dog("Fido")

# Both share the same class-level list
rex.tricks.append("roll over")
print(fido.tricks)   # ['roll over'] -- fido sees it too!

# Now assign a new list to rex.tricks -- this creates an INSTANCE variable
rex.tricks = ["shake"]

print(rex.tricks)    # ['shake']           -- instance variable (shadows class)
print(fido.tricks)   # ['roll over']       -- still the class variable
print(Dog.tricks)    # ['roll over']       -- class variable unchanged
```

This is a common source of confusion. The rule is simple:

- **Reading** `obj.attr` may fall through to the class.
- **Writing** `obj.attr = value` always writes to the **instance**.

## Using Class Variables Correctly

### Tracking all instances

```python
class Employee:
    all_employees = []    # Shared across all instances
    count = 0

    def __init__(self, name):
        self.name = name
        Employee.all_employees.append(self)
        Employee.count += 1     # Modify via the CLASS, not self

e1 = Employee("Alice")
e2 = Employee("Bob")

print(Employee.count)            # 2
print(Employee.all_employees)    # [<Employee>, <Employee>]
```

**Important**: Use `Employee.count += 1`, not `self.count += 1`. The latter would create an instance variable that shadows the class variable.

### Shared constants

```python
class Circle:
    PI = 3.14159265358979    # Constant, shared by all circles

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return Circle.PI * self.radius ** 2

c = Circle(5)
print(c.area())   # 78.53981633974483
```

## Modifying Class State with `@classmethod`

`@classmethod` methods receive the class as their first argument (`cls`). They are the proper way to modify class variables:

```python
class Player:
    max_health = 100

    def __init__(self, name):
        self.name = name
        self.health = Player.max_health

    @classmethod
    def set_difficulty(cls, difficulty):
        if difficulty == "easy":
            cls.max_health = 150
        elif difficulty == "hard":
            cls.max_health = 50
        else:
            cls.max_health = 100

# Default difficulty
p1 = Player("Alice")
print(p1.health)   # 100

# Change difficulty for all future players
Player.set_difficulty("hard")
p2 = Player("Bob")
print(p2.health)   # 50

# p1's health is unchanged (it was set at creation time)
print(p1.health)   # 100
```

## When to Use Each

| Use Case | Variable Type | Why |
|----------|---------------|-----|
| Data unique to each object (name, age, balance) | Instance variable | Each object needs its own copy |
| Shared constants (PI, species name) | Class variable | One value for all instances |
| Counters/registries tracking all instances | Class variable | Needs to be shared |
| Configuration/defaults | Class variable | Can be overridden per-instance if needed |
| Mutable shared state (lists, dicts) | Be very careful! | Mutating affects all instances |

## A Complete Example

```python
class Student:
    school = "Python Academy"   # Class variable
    student_count = 0           # Class variable

    def __init__(self, name, grade):
        self.name = name        # Instance variable
        self.grade = grade      # Instance variable
        Student.student_count += 1

    @classmethod
    def get_school_info(cls):
        return f"{cls.school} has {cls.student_count} students"

s1 = Student("Alice", "A")
s2 = Student("Bob", "B")
s3 = Student("Charlie", "A")

print(Student.get_school_info())   # Python Academy has 3 students
print(s1.school)                   # Python Academy
print(s1.name)                     # Alice
```

## Key Concepts

- **Class variables** are defined in the class body and shared by all instances.
- **Instance variables** are set on `self` (usually in `__init__`) and unique to each object.
- Attribute lookup: Python checks the instance first, then the class.
- **Assigning** to `self.attr` always creates or updates an **instance** variable, potentially shadowing a class variable.
- **Mutating** a class variable (e.g., appending to a shared list) affects all instances.
- Use `ClassName.var` or `cls.var` (in a classmethod) to explicitly modify class variables.
- `@classmethod` receives the class as `cls` and is the proper way to modify class-level state.

## Common Mistakes

**1. Mutable class variables shared unintentionally:**
```python
class Dog:
    tricks = []   # All dogs share this list!

    def add_trick(self, trick):
        self.tricks.append(trick)   # Mutates the shared list

# Fix: make tricks an instance variable in __init__
class Dog:
    def __init__(self):
        self.tricks = []   # Each dog gets its own list
```

**2. Using `self` to increment a class counter:**
```python
class Item:
    count = 0

    def __init__(self):
        self.count += 1    # Creates instance variable = 1, does NOT update class

# Fix: use the class name
class Item:
    count = 0

    def __init__(self):
        Item.count += 1    # Correctly increments the class variable
```

**3. Not understanding when shadowing occurs:**
```python
class Config:
    debug = False

c = Config()
print(c.debug)       # False (reads from class)

c.debug = True       # Creates an INSTANCE variable
print(c.debug)       # True (reads from instance)
print(Config.debug)  # False (class variable unchanged)
```

## Exercises

| Exercise | Description |
|----------|-------------|
| ex13 | Create a `Cat` class with a class variable `species = "Felis catus"`. Create two instances and verify they share the same species. |
| ex14 | Create a `Counter` class with a class variable `total` that tracks how many instances have been created. Each call to `Counter()` should increment `total`. |
| ex15 | Create a `Config` class with class variables `theme = "light"` and `language = "en"`. Add a `@classmethod` called `set_theme` to change the theme. Demonstrate that changing the theme via the classmethod affects all instances. |
| ex16 | Create a `Tracker` class that keeps a class-level list of all instance names. The constructor takes a `name` parameter. Add a `@classmethod` called `get_all_names` that returns the list of names. |
