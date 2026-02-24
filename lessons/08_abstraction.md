# Chapter 8: Abstraction

## What Is Abstraction?

Abstraction means hiding implementation details and exposing only what matters. You define *what* an object should do without specifying *how* it does it. The "how" is left to concrete subclasses.

Think of a wall socket. You know the interface: plug something in, get electricity. You do not need to know about transformers, power grids, or wiring. The socket is an abstraction over the electrical system.

In OOP, abstraction is achieved by defining classes that specify a set of methods that must exist, without providing their implementations. These are called **abstract classes**.

```python
# Conceptual example — what we WANT to express:
# "Every payment processor must have a process_payment() method"
# "But I won't define HOW — each processor does it differently"
```

---

## Abstract Base Classes (abc module)

Python provides the `abc` module (Abstract Base Classes) to formalize abstraction. An abstract class is a class that cannot be instantiated directly — it exists only to be subclassed.

```python
from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount):
        """Process a payment of the given amount."""
        pass

    @abstractmethod
    def refund(self, transaction_id):
        """Refund a previous transaction."""
        pass
```

`ABC` is a helper class you inherit from. It works with `@abstractmethod` to enforce the rules.

---

## The @abstractmethod Decorator

Marking a method with `@abstractmethod` means: "Any subclass **must** override this method, or it cannot be instantiated either."

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

# Concrete subclass — implements ALL abstract methods
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

r = Rectangle(3, 4)
print(r.area())       # 12
print(r.perimeter())  # 14
```

---

## Why You Cannot Instantiate ABCs

If you try to create an instance of an abstract class, Python raises `TypeError`. This is the whole point — abstract classes are blueprints, not finished products.

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

# This FAILS:
try:
    a = Animal()
except TypeError as e:
    print(e)
# Can't instantiate abstract class Animal with abstract method speak
```

If a subclass forgets to implement an abstract method, it is *also* abstract and cannot be instantiated:

```python
class Dog(Animal):
    pass  # Forgot to implement speak()!

try:
    d = Dog()
except TypeError as e:
    print(e)
# Can't instantiate abstract class Dog with abstract method speak

# This works — speak() is implemented
class Cat(Animal):
    def speak(self):
        return "Meow"

c = Cat()  # No error
```

This gives you a safety net that plain inheritance does not: you get an immediate, clear error if a required method is missing.

---

## Mixing Abstract and Concrete Methods

An abstract class can have both abstract methods (must be overridden) and concrete methods (inherited as-is). This is useful for providing shared behavior alongside the required interface.

```python
from abc import ABC, abstractmethod

class DatabaseConnection(ABC):
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.connected = False

    @abstractmethod
    def connect(self):
        """Establish a connection. Subclasses must implement."""
        pass

    @abstractmethod
    def execute(self, query):
        """Run a query. Subclasses must implement."""
        pass

    # Concrete method — shared by all subclasses
    def disconnect(self):
        self.connected = False
        print(f"Disconnected from {self.host}:{self.port}")

    # Concrete method using abstract methods
    def execute_and_close(self, query):
        self.connect()
        result = self.execute(query)
        self.disconnect()
        return result

class PostgresConnection(DatabaseConnection):
    def connect(self):
        self.connected = True
        print(f"Connected to PostgreSQL at {self.host}:{self.port}")

    def execute(self, query):
        print(f"PostgreSQL executing: {query}")
        return []

db = PostgresConnection("localhost", 5432)
db.execute_and_close("SELECT * FROM users")
# Connected to PostgreSQL at localhost:5432
# PostgreSQL executing: SELECT * FROM users
# Disconnected from localhost:5432
```

---

## Abstract Properties

You can also make properties abstract, requiring subclasses to define them.

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @property
    @abstractmethod
    def max_speed(self):
        """Return the maximum speed in km/h."""
        pass

    @property
    @abstractmethod
    def fuel_type(self):
        """Return the fuel type as a string."""
        pass

    def describe(self):
        return f"A {self.fuel_type} vehicle with max speed {self.max_speed} km/h"

class ElectricCar(Vehicle):
    @property
    def max_speed(self):
        return 200

    @property
    def fuel_type(self):
        return "electric"

car = ElectricCar()
print(car.describe())  # A electric vehicle with max speed 200 km/h
```

Note the decorator order: `@property` goes above `@abstractmethod`. (In older Python versions the order mattered more; in modern Python both orders work, but `@property` on top is conventional.)

---

## Using ABCs as Interfaces

Python does not have a formal `interface` keyword like Java. But you can use ABCs with *only* abstract methods to achieve the same effect. A class can inherit from multiple ABCs, effectively implementing multiple interfaces.

```python
from abc import ABC, abstractmethod

class Printable(ABC):
    @abstractmethod
    def to_string(self):
        pass

class Saveable(ABC):
    @abstractmethod
    def save(self, filepath):
        pass

class Loadable(ABC):
    @abstractmethod
    def load(self, filepath):
        pass

# A class that "implements" multiple interfaces
class Document(Printable, Saveable, Loadable):
    def __init__(self, content=""):
        self.content = content

    def to_string(self):
        return self.content

    def save(self, filepath):
        with open(filepath, "w") as f:
            f.write(self.content)
        print(f"Saved to {filepath}")

    def load(self, filepath):
        with open(filepath, "r") as f:
            self.content = f.read()
        print(f"Loaded from {filepath}")

# Functions that depend on specific interfaces
def print_item(item: Printable):
    print(item.to_string())

def backup(item: Saveable):
    item.save("/tmp/backup.txt")
```

This pattern lets you compose capabilities precisely. A class only needs to implement the interfaces that are relevant to it.

---

## ABCs vs Duck Typing: When to Use Each

Python gives you both options. Here is when each makes sense.

### Use duck typing when:
- The interface is simple (one or two methods).
- You are writing small scripts or prototypes.
- The "contract" is obvious from context.
- You trust that collaborators will read the documentation.

```python
# Duck typing is fine here — .read() is a well-known pattern
def process(source):
    return source.read()
```

### Use ABCs when:
- You are building a framework or library that others extend.
- The contract has multiple methods that must all be present.
- You want clear error messages when a subclass is incomplete.
- You are working on a large team and need explicit interfaces.

```python
from abc import ABC, abstractmethod

# ABC is better here — the contract is complex and must be complete
class StorageBackend(ABC):
    @abstractmethod
    def store(self, key, data):
        pass

    @abstractmethod
    def retrieve(self, key):
        pass

    @abstractmethod
    def delete(self, key):
        pass

    @abstractmethod
    def list_keys(self):
        pass
```

### A practical comparison

```python
# Without ABC — error happens deep in the code, hard to debug
class BadPlugin:
    def initialize(self):
        print("Initialized")
    # Forgot execute()!

def run_plugin(plugin):
    plugin.initialize()
    plugin.execute()  # AttributeError at runtime, maybe much later

# With ABC — error happens immediately at instantiation
from abc import ABC, abstractmethod

class Plugin(ABC):
    @abstractmethod
    def initialize(self):
        pass

    @abstractmethod
    def execute(self):
        pass

class BadPlugin(Plugin):
    def initialize(self):
        print("Initialized")
    # Forgot execute()!

p = BadPlugin()  # TypeError RIGHT HERE — clear and immediate
```

---

## Key Concepts

- **Abstraction** hides implementation details behind a defined interface.
- **Abstract Base Classes (ABCs)** are classes that cannot be instantiated directly. They define the contract that subclasses must follow.
- **@abstractmethod** forces subclasses to provide an implementation. Missing implementations cause `TypeError` at instantiation.
- ABCs can mix **abstract and concrete methods**, providing both required interfaces and shared behavior.
- **Abstract properties** work the same way — subclasses must define them.
- Multiple ABCs can be combined to simulate **interfaces**, giving you fine-grained control over what a class must support.
- Choose **duck typing** for simplicity and **ABCs** for safety and clarity in larger systems.

---

## Common Mistakes

**1. Forgetting to inherit from ABC, making @abstractmethod do nothing.**

```python
from abc import abstractmethod

class Shape:  # Missing ABC!
    @abstractmethod
    def area(self):
        pass

s = Shape()  # No error — @abstractmethod is silently ignored
```

Fix: Always inherit from `ABC` (or set `metaclass=ABCMeta`).

```python
from abc import ABC, abstractmethod

class Shape(ABC):  # Now it works
    @abstractmethod
    def area(self):
        pass
```

**2. Putting logic in abstract methods and expecting it to run automatically.**

```python
from abc import ABC, abstractmethod

class Base(ABC):
    @abstractmethod
    def setup(self):
        print("Base setup")  # This does NOT run automatically

class Child(Base):
    def setup(self):
        print("Child setup")  # Base.setup() is never called

c = Child()
c.setup()  # Only prints "Child setup"
```

Fix: If you want the parent logic to run, call `super()` explicitly.

```python
class Child(Base):
    def setup(self):
        super().setup()       # Now prints "Base setup"
        print("Child setup")  # Then prints "Child setup"
```

**3. Trying to instantiate an ABC "just to test it."**

```python
from abc import ABC, abstractmethod

class Logger(ABC):
    @abstractmethod
    def log(self, msg):
        pass

# "I just want to test the base class..."
logger = Logger()  # TypeError!
```

Fix: Create a minimal concrete subclass for testing.

```python
class TestLogger(Logger):
    def log(self, msg):
        self.last_message = msg

logger = TestLogger()
logger.log("test")
```

---

## Exercises

| Exercise | Topic | Description |
|----------|-------|-------------|
| ex31 | Basic ABC | Create an abstract class `Serializer` with abstract methods `serialize(data)` and `deserialize(text)`. Implement `JSONSerializer` and `CSVSerializer` concrete subclasses. Verify that `Serializer` cannot be instantiated directly. |
| ex32 | Abstract Properties | Create an abstract class `Appliance` with abstract properties `power_usage` (watts) and `category` (string), plus a concrete method `annual_cost(price_per_kwh)` that calculates yearly electricity cost assuming 8 hours/day use. Implement `WashingMachine` and `Refrigerator`. |
| ex33 | ABCs as Interfaces | Define two ABCs: `Drawable` (with `draw()`) and `Resizable` (with `resize(factor)`). Create a `Circle` class that implements both. Create a `Label` class that implements only `Drawable`. Write a function `resize_all(items)` that resizes only the items that are `Resizable`. |
| ex34 | ABC with Shared Logic | Create an abstract class `DataPipeline` with abstract methods `extract()`, `transform(data)`, and `load(data)`, plus a concrete method `run()` that calls all three in order. Implement `CSVToJSONPipeline` that reads CSV data and converts it to JSON format. |
