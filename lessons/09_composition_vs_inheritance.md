# Chapter 9: Composition vs Inheritance

## Two Ways to Build Complex Objects

When you need to build a class that reuses functionality from other classes, you have two fundamental options:

- **Inheritance ("is-a")**: A `Dog` *is an* `Animal`. The child class *is a kind of* the parent.
- **Composition ("has-a")**: A `Car` *has an* `Engine`. The outer object *contains* another object.

Both are valid. The skill is knowing which to use when.

```python
# Inheritance: Dog IS an Animal
class Animal:
    def breathe(self):
        return "breathing"

class Dog(Animal):
    def bark(self):
        return "Woof!"

# Composition: Car HAS an Engine
class Engine:
    def start(self):
        return "Engine running"

class Car:
    def __init__(self):
        self.engine = Engine()  # Car contains an Engine

    def start(self):
        return self.engine.start()
```

---

## Composition: Objects Containing Objects

Composition means storing an instance of one class as an attribute of another. The outer object uses the inner object's methods to do its work.

```python
class CPU:
    def __init__(self, cores, speed_ghz):
        self.cores = cores
        self.speed_ghz = speed_ghz

    def process(self, task):
        return f"Processing '{task}' on {self.cores} cores at {self.speed_ghz}GHz"

class RAM:
    def __init__(self, size_gb):
        self.size_gb = size_gb

    def allocate(self, amount_gb):
        if amount_gb <= self.size_gb:
            return f"Allocated {amount_gb}GB of {self.size_gb}GB"
        return "Not enough memory"

class Storage:
    def __init__(self, size_tb):
        self.size_tb = size_tb

    def store(self, filename):
        return f"Stored '{filename}' on {self.size_tb}TB drive"

class Computer:
    def __init__(self, cpu, ram, storage):
        self.cpu = cpu
        self.ram = ram
        self.storage = storage

    def run_program(self, name, memory_needed):
        print(self.ram.allocate(memory_needed))
        print(self.cpu.process(name))
        print(self.storage.store(f"{name}_output.dat"))

# Build a computer from components
pc = Computer(
    cpu=CPU(cores=8, speed_ghz=3.5),
    ram=RAM(size_gb=16),
    storage=Storage(size_tb=1),
)
pc.run_program("data_analysis", 4)
# Allocated 4GB of 16GB
# Processing 'data_analysis' on 8 cores at 3.5GHz
# Stored 'data_analysis_output.dat' on 1TB drive
```

A `Computer` is not a kind of `CPU`. It *has* a CPU. This is composition.

---

## Delegation: Forwarding Method Calls

Delegation is a pattern where the outer object passes method calls through to an inner object. The outer object does not do the work itself — it delegates.

```python
class Printer:
    def print_document(self, doc):
        return f"Printing: {doc}"

class Scanner:
    def scan_document(self):
        return "Scanned document"

class AllInOnePrinter:
    """Combines printer and scanner via delegation."""

    def __init__(self):
        self._printer = Printer()
        self._scanner = Scanner()

    def print_document(self, doc):
        return self._printer.print_document(doc)  # Delegate to Printer

    def scan_document(self):
        return self._scanner.scan_document()  # Delegate to Scanner

    def copy_document(self):
        scanned = self.scan_document()
        return self.print_document(scanned)

device = AllInOnePrinter()
print(device.print_document("report.pdf"))  # Printing: report.pdf
print(device.scan_document())                # Scanned document
print(device.copy_document())                # Printing: Scanned document
```

`AllInOnePrinter` is not a `Printer` and not a `Scanner`. It delegates to both. If you later replace `Printer` with `LaserPrinter`, only the internal wiring changes — the public interface stays the same.

---

## When to Use Composition Over Inheritance

### The "favor composition over inheritance" principle

This is one of the most cited guidelines in software design (from the *Gang of Four* book). It does not mean "never use inheritance." It means: **when in doubt, prefer composition.**

Here is why.

### Problem 1: Inheritance creates tight coupling

```python
# Inheritance: child is tightly coupled to parent
class Report:
    def generate(self):
        data = self.fetch_data()  # What if this changes?
        return self.format(data)

    def fetch_data(self):
        return {"sales": 1000}

    def format(self, data):
        return str(data)

class HTMLReport(Report):
    def format(self, data):
        return f"<html><body>{data}</body></html>"
```

If `Report.generate()` changes its internal logic, `HTMLReport` might break. The child depends on the parent's implementation, not just its interface.

### Problem 2: Inheritance hierarchies get rigid

```python
# This quickly gets messy
class Animal:
    pass

class FlyingAnimal(Animal):
    def fly(self):
        return "flying"

class SwimmingAnimal(Animal):
    def swim(self):
        return "swimming"

# A duck flies AND swims — which do you inherit from?
# class Duck(FlyingAnimal, SwimmingAnimal): ???
# Now you need multiple inheritance, which adds complexity.
```

### Composition solves both problems

```python
class FlyAbility:
    def fly(self):
        return "flying"

class SwimAbility:
    def swim(self):
        return "swimming"

class Duck:
    def __init__(self):
        self._flying = FlyAbility()
        self._swimming = SwimAbility()

    def fly(self):
        return self._flying.fly()

    def swim(self):
        return self._swimming.swim()

# Easy to mix and match — no hierarchy problems
class Penguin:
    def __init__(self):
        self._swimming = SwimAbility()
        # No flying ability — penguins can't fly

    def swim(self):
        return self._swimming.swim()
```

### Quick Decision Guide

| Question | If Yes | If No |
|----------|--------|-------|
| Is it truly an "is-a" relationship? | Consider inheritance | Use composition |
| Does the child need to override many parent methods? | Use composition | Inheritance may work |
| Will you need to swap behaviors at runtime? | Use composition | Either works |
| Is the hierarchy more than 2-3 levels deep? | Refactor to composition | Inheritance is fine |

---

## Dependency Injection

Dependency injection means passing objects in from outside rather than creating them internally. This makes code flexible and testable.

### Without dependency injection (hard to change or test):

```python
class OrderProcessor:
    def __init__(self):
        self.payment = StripePayment()   # Hardcoded dependency
        self.notifier = EmailNotifier()  # Hardcoded dependency

    def process(self, order):
        self.payment.charge(order.total)
        self.notifier.send(f"Order {order.id} confirmed")
```

### With dependency injection (flexible and testable):

```python
class OrderProcessor:
    def __init__(self, payment_gateway, notifier):
        self.payment = payment_gateway  # Injected from outside
        self.notifier = notifier        # Injected from outside

    def process(self, order):
        self.payment.charge(order.total)
        self.notifier.send(f"Order {order.id} confirmed")

# Production use
processor = OrderProcessor(
    payment_gateway=StripePayment(),
    notifier=EmailNotifier(),
)

# Testing — swap in fakes without changing OrderProcessor
class FakePayment:
    def charge(self, amount):
        self.last_charge = amount

class FakeNotifier:
    def send(self, message):
        self.last_message = message

test_processor = OrderProcessor(
    payment_gateway=FakePayment(),
    notifier=FakeNotifier(),
)
```

Dependency injection is composition in action: the `OrderProcessor` *has* a payment gateway and a notifier. What specific implementations it uses is decided from outside, not inside.

---

## Real-World Examples

### Example 1: Game characters (composition wins)

```python
class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def attack(self):
        return f"Attacks with {self.name} for {self.damage} damage"

class Armor:
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense

    def defend(self):
        return f"{self.name} absorbs {self.defense} damage"

class Character:
    def __init__(self, name, weapon, armor):
        self.name = name
        self.weapon = weapon
        self.armor = armor
        self.health = 100

    def attack(self):
        return f"{self.name}: {self.weapon.attack()}"

    def defend(self):
        return f"{self.name}: {self.armor.defend()}"

    def equip_weapon(self, new_weapon):
        self.weapon = new_weapon  # Swap at runtime!

# Characters can change equipment dynamically
hero = Character("Aria", Weapon("Sword", 15), Armor("Shield", 10))
print(hero.attack())  # Aria: Attacks with Sword for 15 damage

hero.equip_weapon(Weapon("Magic Staff", 25))
print(hero.attack())  # Aria: Attacks with Magic Staff for 25 damage
```

Inheritance cannot handle this — a `SwordCharacter` subclass would be stuck with swords forever.

### Example 2: Logging with strategy (composition)

```python
class FileWriter:
    def write(self, text):
        print(f"[File] {text}")

class ConsoleWriter:
    def write(self, text):
        print(f"[Console] {text}")

class Logger:
    def __init__(self, writer, prefix="LOG"):
        self.writer = writer
        self.prefix = prefix

    def log(self, message):
        self.writer.write(f"[{self.prefix}] {message}")

# Same Logger, different behaviors
file_logger = Logger(FileWriter(), prefix="APP")
console_logger = Logger(ConsoleWriter(), prefix="DEBUG")

file_logger.log("Application started")    # [File] [APP] Application started
console_logger.log("Variable x = 42")     # [Console] [DEBUG] Variable x = 42
```

### Example 3: When inheritance IS the right choice

```python
# Genuine "is-a" hierarchy with shared behavior
class HTTPError(Exception):
    def __init__(self, status_code, message):
        self.status_code = status_code
        super().__init__(message)

class NotFoundError(HTTPError):
    def __init__(self, resource):
        super().__init__(404, f"{resource} not found")

class ForbiddenError(HTTPError):
    def __init__(self, action):
        super().__init__(403, f"Forbidden: {action}")

# Exception handling relies on inheritance hierarchy
try:
    raise NotFoundError("/api/users/99")
except HTTPError as e:
    print(f"HTTP {e.status_code}: {e}")
# HTTP 404: /api/users/99 not found
```

Exceptions are a textbook case for inheritance. A `NotFoundError` genuinely *is* an `HTTPError`.

---

## Key Concepts

- **Inheritance** models "is-a" relationships. A subclass is a specialized version of its parent.
- **Composition** models "has-a" relationships. An object contains and uses other objects.
- **Delegation** forwards method calls from the outer object to an inner component.
- **"Favor composition over inheritance"** means to default to composition unless inheritance is clearly the better fit.
- **Dependency injection** passes dependencies in from outside, making code flexible and testable.
- Use inheritance for genuine type hierarchies (exceptions, clearly shared identity). Use composition for assembling behavior from parts.
- Composition allows **runtime flexibility** — you can swap components. Inheritance is fixed at class definition time.

---

## Common Mistakes

**1. Using inheritance when the relationship is really "has-a."**

```python
# Bad: a Stack is NOT a list — it restricts list behavior
class Stack(list):
    def push(self, item):
        self.append(item)
    # Problem: users can still call .insert(), .sort(), etc.

# Good: a Stack HAS a list internally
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

**2. Creating deep inheritance hierarchies when flat composition would work.**

```python
# Bad: 5 levels deep, very fragile
# Animal -> Mammal -> DomesticMammal -> Pet -> Dog

# Good: compose behaviors
class Dog:
    def __init__(self):
        self.movement = WalkingMovement()
        self.diet = OmnivoreDiet()
        self.social = DomesticBehavior()
```

**3. Hardcoding dependencies instead of injecting them.**

```python
# Bad: cannot test or swap the database
class UserService:
    def __init__(self):
        self.db = PostgresDatabase()  # Hardcoded!

# Good: inject the dependency
class UserService:
    def __init__(self, db):
        self.db = db  # Caller decides which database
```

---

## Exercises

| Exercise | Topic | Description |
|----------|-------|-------------|
| ex35 | Basic Composition | Create an `Address` class and a `Person` class where each `Person` has an `Address`. Implement a `full_address()` method on `Person` that delegates to `Address`. Create multiple people who share the same address and demonstrate that changing the address object updates all of them. |
| ex36 | Delegation | Build a `MusicPlayer` class that contains a `Playlist` and an `AudioEngine`. `MusicPlayer` should delegate `add_song()` and `remove_song()` to `Playlist`, and `play()` and `stop()` to `AudioEngine`. The player should coordinate between them (e.g., `play_next()` gets the next song from the playlist and plays it on the engine). |
| ex37 | Dependency Injection | Create a `ReportGenerator` that takes a `DataSource` and a `Formatter` via its constructor. Implement `DatabaseSource` and `APISource` as data sources, and `HTMLFormatter` and `PlainTextFormatter` as formatters. Show that you can mix and match any source with any formatter. |
| ex38 | Refactoring to Composition | Start with an inheritance-based design: `Robot(WalkingMixin, FlyingMixin, ShootingMixin)`. Refactor it to use composition where a `Robot` has a list of `Ability` objects. Each ability has a `use()` method. The robot's `perform(ability_name)` method finds and uses the right ability. |
