# OOP Exerciser

A Rustlings-style Python exerciser for learning Object-Oriented Programming from first principles. 50 progressive exercises across 12 chapters, with theory lessons, automated test checking, hints, and progress tracking.

## Requirements

- Python 3.10+
- No external dependencies

## Quick Start

```bash
# See all exercises
python oop_exerciser.py list

# Start with the first unsolved exercise
python oop_exerciser.py next

# Read the theory lesson for a chapter
python oop_exerciser.py lesson 01

# Get a hint when stuck
python oop_exerciser.py hint

# Watch mode — auto-reruns on file save
python oop_exerciser.py watch
```

## How It Works

1. Run `python oop_exerciser.py next` to see your current exercise
2. Open the exercise file (e.g., `exercises/01_classes_and_objects/ex01_first_class.py`)
3. Read the docstring, fill in the `# TODO` sections
4. Save the file and run `next` again (or use `watch` for auto-rerun)
5. When all tests pass, the exercise is marked complete and you move to the next one

## Commands

| Command | Description |
|---------|-------------|
| `next` | Run the next unsolved exercise |
| `run <name>` | Run a specific exercise |
| `list` | Show all exercises with completion status |
| `hint [name]` | Show progressive hints (run multiple times for more hints) |
| `lesson <chapter>` | Display theory lesson (e.g., `lesson 01` or `lesson 05`) |
| `verify` | Run all exercises in order, stop at first failure |
| `watch` | Auto-rerun on file changes |
| `reset [name]` | Reset one exercise's progress |
| `reset --all` | Reset all progress |

## Chapters

| # | Topic | Exercises |
|---|-------|-----------|
| 01 | Classes & Objects | ex01-ex04 |
| 02 | Attributes & Methods | ex05-ex08 |
| 03 | Constructors | ex09-ex12 |
| 04 | Instance vs Class Variables | ex13-ex16 |
| 05 | Encapsulation | ex17-ex21 |
| 06 | Inheritance | ex22-ex26 |
| 07 | Polymorphism | ex27-ex30 |
| 08 | Abstraction | ex31-ex34 |
| 09 | Composition vs Inheritance | ex35-ex38 |
| 10 | Magic/Dunder Methods | ex39-ex43 |
| 11 | SOLID Principles | ex44-ex47 |
| 12 | Mini-Projects | ex48-ex50 |
