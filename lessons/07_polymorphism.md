# Chapter 7: Polymorphism

## What Is Polymorphism?

Polymorphism comes from Greek: **poly** (many) + **morph** (form). In programming, it means that a single interface can work with objects of different types. You write code that calls a method, and the *actual* behavior depends on the type of object that receives the call.

This is powerful because it lets you write general-purpose code that works with objects it has never seen before — as long as those objects follow the expected interface.

```python
# Three completely different classes, same method name
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Parrot:
    def speak(self):
        return "Polly wants a cracker!"

# One function that works with ALL of them
def make_it_speak(animal):
    print(animal.speak())

make_it_speak(Dog())     # Woof!
make_it_speak(Cat())     # Meow!
make_it_speak(Parrot())  # Polly wants a cracker!
```

Notice that `make_it_speak` never checks what type `animal` is. It just calls `.speak()` and trusts that the object knows what to do. That is polymorphism.

---

## Method Overriding as Polymorphism

The most common form of polymorphism in OOP is **method overriding** — a subclass provides its own implementation of a method defined in its parent class.

```python
class Shape:
    def area(self):
        return 0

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

# Same method call, different behavior
shapes = [Rectangle(3, 4), Circle(5), Rectangle(10, 2)]
for shape in shapes:
    print(f"Area: {shape.area()}")
# Area: 12
# Area: 78.53975
# Area: 20
```

When Python executes `shape.area()`, it looks up the method on the *actual* object's class, not on the variable's declared type. This is called **dynamic dispatch**.

---

## Duck Typing: Python's Philosophy

> "If it walks like a duck and quacks like a duck, then it must be a duck."

Python does not require objects to share a common base class to be used polymorphically. If an object has the right method, it works. This is **duck typing** — Python cares about what an object *can do*, not what it *is*.

```python
class File:
    def read(self):
        return "data from file"

class HttpResponse:
    def read(self):
        return "data from network"

class StringBuffer:
    def read(self):
        return "data from memory"

# This function works with ANY object that has a .read() method
def process_data(source):
    data = source.read()
    print(f"Processing: {data}")

process_data(File())          # Works
process_data(HttpResponse())  # Works
process_data(StringBuffer())  # Works
```

These three classes share no parent class. They are completely unrelated. But they all have `.read()`, so they all work with `process_data`. That is duck typing in action.

---

## Python vs Java: Different Approaches to Polymorphism

In Java or C#, you must declare a shared interface or base class to use polymorphism:

```java
// Java requires explicit interfaces
interface Readable {
    String read();
}

class File implements Readable {
    public String read() { return "file data"; }
}
```

In Python, no such declaration is required. Any object with the right methods just works. This makes Python more flexible but also means errors show up at runtime rather than compile time.

```python
# Python: no interface declaration needed
class File:
    def read(self):
        return "file data"

# Just use it — Python trusts you
def process(source):
    return source.read()
```

Python *does* offer Abstract Base Classes (covered in Chapter 8) for when you want more structure, but they are optional, not mandatory.

---

## isinstance() and issubclass()

Sometimes you need to check types explicitly. Python provides two built-in functions for this.

### isinstance(object, class)

Checks if an object is an instance of a class (or any of its subclasses).

```python
class Animal:
    pass

class Dog(Animal):
    pass

rex = Dog()

print(isinstance(rex, Dog))     # True
print(isinstance(rex, Animal))  # True  (Dog IS an Animal)
print(isinstance(rex, str))     # False

# You can check multiple types at once with a tuple
print(isinstance(rex, (Dog, str)))  # True (matches Dog)
```

### issubclass(class, class)

Checks the class hierarchy itself, not instances.

```python
print(issubclass(Dog, Animal))  # True
print(issubclass(Animal, Dog))  # False (Animal is NOT a Dog)
print(issubclass(Dog, Dog))     # True  (a class is a subclass of itself)
```

### When to Use Type Checks

Use `isinstance()` sparingly. Frequent type checking is often a sign that your code is not using polymorphism effectively. Instead of this:

```python
# Bad: manual type checking defeats the purpose of polymorphism
def calculate_area(shape):
    if isinstance(shape, Rectangle):
        return shape.width * shape.height
    elif isinstance(shape, Circle):
        return 3.14159 * shape.radius ** 2
```

Prefer this:

```python
# Good: let polymorphism do the work
def calculate_area(shape):
    return shape.area()
```

---

## Processing Heterogeneous Collections

One of the most practical uses of polymorphism is iterating over a collection of mixed types and treating them uniformly.

```python
class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_pay(self):
        return 0

class SalariedEmployee(Employee):
    def __init__(self, name, annual_salary):
        super().__init__(name)
        self.annual_salary = annual_salary

    def calculate_pay(self):
        return self.annual_salary / 12

class HourlyEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked

class Contractor(Employee):
    def __init__(self, name, project_fee):
        super().__init__(name)
        self.project_fee = project_fee

    def calculate_pay(self):
        return self.project_fee

# Mixed collection — polymorphism handles it cleanly
staff = [
    SalariedEmployee("Alice", 96000),
    HourlyEmployee("Bob", 25, 160),
    Contractor("Charlie", 5000),
    SalariedEmployee("Diana", 84000),
]

total_payroll = 0
for person in staff:
    pay = person.calculate_pay()
    print(f"{person.name}: ${pay:,.2f}")
    total_payroll += pay

print(f"Total payroll: ${total_payroll:,.2f}")
# Alice: $8,000.00
# Bob: $4,000.00
# Charlie: $5,000.00
# Diana: $7,000.00
# Total payroll: $24,000.00
```

The loop does not know or care which subclass each person belongs to. It calls `calculate_pay()` and gets the right answer every time.

---

## Real-World Examples

### Logging to different destinations

```python
class ConsoleLogger:
    def log(self, message):
        print(f"[CONSOLE] {message}")

class FileLogger:
    def __init__(self, filename):
        self.filename = filename

    def log(self, message):
        with open(self.filename, "a") as f:
            f.write(f"[FILE] {message}\n")

class NullLogger:
    def log(self, message):
        pass  # Silently discard — useful for testing

# Application code does not care which logger it gets
class Application:
    def __init__(self, logger):
        self.logger = logger

    def do_work(self):
        self.logger.log("Starting work...")
        # ... actual work ...
        self.logger.log("Work complete.")

app = Application(ConsoleLogger())
app.do_work()
```

### Polymorphic built-in functions

Python's built-in `len()` is polymorphic — it works on strings, lists, dicts, sets, and any object with `__len__`:

```python
print(len("hello"))       # 5
print(len([1, 2, 3]))     # 3
print(len({"a": 1}))      # 1

class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

p = Playlist(["Song A", "Song B"])
print(len(p))  # 2 — works because __len__ is defined
```

---

## Key Concepts

- **Polymorphism** means one interface, many implementations. The same method call produces different behavior depending on the object's type.
- **Method overriding** is the most common form: subclasses redefine parent methods.
- **Duck typing** is Python's approach: if an object has the right methods, it works — no shared base class required.
- **Dynamic dispatch** means Python resolves method calls at runtime based on the actual object type.
- **isinstance()** checks if an object is an instance of a class or its subclasses. Use it sparingly.
- **Heterogeneous collections** — lists containing mixed types — are where polymorphism shines in practice.
- Prefer polymorphism over `if/elif` type-checking chains.

---

## Common Mistakes

**1. Forgetting to override a method, causing the parent's default to run silently.**

```python
class Shape:
    def area(self):
        return 0  # Default that hides bugs

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    # Forgot to define area()!

t = Triangle(6, 4)
print(t.area())  # 0 — wrong, but no error raised
```

Fix: Use Abstract Base Classes (Chapter 8) to force subclasses to implement required methods.

**2. Over-using isinstance() instead of relying on polymorphism.**

```python
# Bad — this grows with every new type
def describe(animal):
    if isinstance(animal, Dog):
        return "A dog that barks"
    elif isinstance(animal, Cat):
        return "A cat that meows"

# Good — each class knows how to describe itself
def describe(animal):
    return animal.describe()
```

**3. Assuming duck typing means no errors — it just means late errors.**

```python
def process(source):
    return source.read()

process(42)  # AttributeError: 'int' object has no attribute 'read'
```

Duck typing shifts errors from compile time to runtime. Write tests to catch these.

---

## Exercises

| Exercise | Topic | Description |
|----------|-------|-------------|
| ex27 | Method Overriding | Create a `Notification` base class with a `send()` method. Implement `EmailNotification`, `SMSNotification`, and `PushNotification` subclasses that each override `send()` to return a string describing how the notification is sent. Write a function `send_all(notifications)` that calls `send()` on each item in a list. |
| ex28 | Duck Typing | Create three unrelated classes — `CSVExporter`, `JSONExporter`, and `XMLExporter` — each with an `export(data)` method that returns a formatted string. Write a function `export_data(exporter, data)` that works with any of them without type checking. |
| ex29 | Heterogeneous Collections | Build a `Vehicle` hierarchy with `Car`, `Truck`, and `Motorcycle` subclasses. Each should have a `fuel_cost(distance)` method using different rates. Write a function that takes a list of mixed vehicles and a distance, and returns the total fuel cost. |
| ex30 | isinstance and Polymorphism | Create a `MediaPlayer` that holds a list of media items (`Song`, `Podcast`, `Audiobook`). Implement a `play_all()` method using polymorphism and a `count_by_type(media_type)` method that uses `isinstance()` to count items of a specific type. |
