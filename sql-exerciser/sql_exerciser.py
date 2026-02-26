#!/usr/bin/env python3
"""
SQL Exerciser — A Rustlings-style CLI runner for SQL exercises.

Usage:
    python sql_exerciser.py next
    python sql_exerciser.py run <name>
    python sql_exerciser.py list
    python sql_exerciser.py hint [name]
    python sql_exerciser.py lesson <chapter>
    python sql_exerciser.py verify
    python sql_exerciser.py watch
    python sql_exerciser.py reset [name] [--all]

Requires Python 3.10+. No external dependencies for CLI.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# ProgressTracker
# ---------------------------------------------------------------------------

class ProgressTracker:
    """Reads and writes progress.json to track completed exercises."""

    def __init__(self, path: Path | None = None) -> None:
        self._path = path or (BASE_DIR / "progress.json")
        self._data: dict[str, Any] = self._load()

    # -- persistence --------------------------------------------------------

    def _load(self) -> dict[str, Any]:
        if self._path.exists():
            try:
                with open(self._path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict) and "completed" in data:
                    return data
            except (json.JSONDecodeError, OSError):
                pass
        return {"completed": [], "version": 1}

    def _save(self) -> None:
        with open(self._path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2)

    # -- public API ---------------------------------------------------------

    def is_completed(self, name: str) -> bool:
        return name in self._data["completed"]

    def mark_completed(self, name: str) -> None:
        if name not in self._data["completed"]:
            self._data["completed"].append(name)
            self._save()

    def mark_incomplete(self, name: str) -> None:
        if name in self._data["completed"]:
            self._data["completed"].remove(name)
            self._save()

    def reset_all(self) -> None:
        self._data["completed"] = []
        self._save()

    def completed_count(self) -> int:
        return len(self._data["completed"])


# ---------------------------------------------------------------------------
# ExerciseRegistry
# ---------------------------------------------------------------------------

class ExerciseRegistry:
    """Parses exercises.json and provides ordered access to exercises."""

    def __init__(self, path: Path | None = None) -> None:
        self._path = path or (BASE_DIR / "exercises.json")
        self._chapters: list[dict[str, Any]] = []
        self._exercises: list[dict[str, Any]] = []
        self._load()

    def _load(self) -> None:
        if not self._path.exists():
            return
        try:
            with open(self._path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, OSError):
            return

        chapters = data if isinstance(data, list) else data.get("chapters", [])
        self._chapters = chapters
        for chapter in chapters:
            chapter_id = chapter.get("id", "")
            chapter_title = chapter.get("title", "")
            lesson = chapter.get("lesson", "")
            for ex in chapter.get("exercises", []):
                ex.setdefault("chapter_id", chapter_id)
                ex.setdefault("chapter_title", chapter_title)
                ex.setdefault("lesson", lesson)
                self._exercises.append(ex)

    # -- public API ---------------------------------------------------------

    def all_exercises(self) -> list[dict[str, Any]]:
        return list(self._exercises)

    def get_exercise(self, name: str) -> dict[str, Any] | None:
        for ex in self._exercises:
            if ex.get("name") == name:
                return ex
        return None

    def get_next_unsolved(self, tracker: ProgressTracker) -> dict[str, Any] | None:
        for ex in self._exercises:
            if not tracker.is_completed(ex["name"]):
                return ex
        return None

    def get_chapter(self, chapter_id: str) -> dict[str, Any] | None:
        for ch in self._chapters:
            cid = ch.get("id", "")
            if cid == chapter_id or cid.startswith(chapter_id + "_"):
                return ch
        return None

    def total_count(self) -> int:
        return len(self._exercises)

    def chapters(self) -> list[dict[str, Any]]:
        return list(self._chapters)


# ---------------------------------------------------------------------------
# Display
# ---------------------------------------------------------------------------

class Display:
    """ANSI-colored terminal output."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    CYAN = "\033[36m"
    DIM = "\033[2m"

    def __init__(self) -> None:
        if sys.platform == "win32":
            os.system("")

    def _c(self, code: str, text: str) -> str:
        return f"{code}{text}{self.RESET}"

    def print_pass(self, name: str, msg: str = "") -> None:
        suffix = f" — {msg}" if msg else ""
        print(f"\n{self._c(self.GREEN + self.BOLD, '  PASS')}  {self._c(self.BOLD, name)}{suffix}\n")

    def print_fail(self, name: str, errors: list[str]) -> None:
        print(f"\n{self._c(self.RED + self.BOLD, '  FAIL')}  {self._c(self.BOLD, name)}\n")
        for err in errors:
            for line in err.splitlines():
                print(f"  {line}")
            print()

    def print_todo_warning(self, todos: list[tuple[int, str]]) -> None:
        print(self._c(self.YELLOW, "  Warning: TODO/FIXME comments found in exercise file:"))
        for lineno, line in todos:
            print(self._c(self.YELLOW, f"    Line {lineno}: {line.strip()}"))
        print()

    def print_list(self, exercises: list[dict[str, Any]], tracker: ProgressTracker,
                   chapters: list[dict[str, Any]]) -> None:
        total = len(exercises)
        completed = tracker.completed_count()
        self.print_progress_bar(completed, total)
        print()

        chapter_exercises: dict[str, list[dict[str, Any]]] = {}
        for ex in exercises:
            cid = ex.get("chapter_id", "unknown")
            chapter_exercises.setdefault(cid, []).append(ex)

        for ch in chapters:
            cid = ch.get("id", "")
            title = ch.get("title", cid)
            print(f"  {self._c(self.BOLD, f'Chapter {cid}: {title}')}")
            for ex in chapter_exercises.get(cid, []):
                name = ex.get("name", "")
                desc = ex.get("title", "")
                done = tracker.is_completed(name)
                mark = self._c(self.GREEN, "[x]") if done else self._c(self.DIM, "[ ]")
                label = self._c(self.DIM, f"{name} - {desc}") if done else f"{name} - {desc}"
                print(f"    {mark} {label}")
            print()

    def print_lesson(self, path: str | Path) -> None:
        lesson_path = BASE_DIR / path
        if not lesson_path.exists():
            print(self._c(self.RED, f"  Lesson file not found: {path}"))
            return
        with open(lesson_path, "r", encoding="utf-8") as f:
            content = f.read()
        print()
        in_code_block = False
        for line in content.splitlines():
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                print(self._c(self.DIM, "  ----"))
                continue
            if in_code_block:
                print(f"    {self._c(self.CYAN, line)}")
            elif line.startswith("# "):
                print(self._c(self.BOLD, f"  {line[2:].upper()}"))
            elif line.startswith("## "):
                print(self._c(self.BOLD, f"  {line[3:]}"))
            elif line.startswith("### "):
                print(self._c(self.BOLD, f"  {line[4:]}"))
            else:
                print(f"  {line}")
        print()

    def print_hint(self, hints: list[str], level: int) -> None:
        if not hints:
            print(self._c(self.YELLOW, "  No hints available for this exercise."))
            return
        idx = min(level, len(hints) - 1)
        showing = idx + 1
        total = len(hints)
        print(f"\n  {self._c(self.YELLOW + self.BOLD, f'Hint {showing}/{total}:')}")
        print(f"  {hints[idx]}")
        if showing < total:
            print(f"\n  {self._c(self.DIM, f'Run hint again for the next hint ({showing + 1}/{total})')}")
        else:
            print(f"\n  {self._c(self.DIM, 'No more hints available.')}")
        print()

    def print_progress_bar(self, completed: int, total: int) -> None:
        if total == 0:
            print("  Progress: [                    ] 0/0")
            return
        width = 20
        filled = int(width * completed / total)
        if completed < total and filled == width:
            filled = width - 1
        bar = "=" * filled
        if completed < total:
            bar += ">"
            bar = bar[:width]
        bar = bar.ljust(width)
        print(f"  Progress: [{bar}] {completed}/{total}")

    def print_watching(self, name: str) -> None:
        print(self._c(self.CYAN, f"  Watching {name} for changes... (Ctrl+C to stop)"))

    def print_all_done(self) -> None:
        print(f"\n{self._c(self.GREEN + self.BOLD, '  All exercises completed! Congratulations!')}\n")

    def print_next_suggestion(self) -> None:
        print(f"  Next: Run `python sql_exerciser.py next`\n")

    def print_hint_suggestion(self, name: str) -> None:
        print(f"  Hint: Run `python sql_exerciser.py hint {name}`")

    def print_lesson_suggestion(self, chapter_id: str) -> None:
        print(f"  Lesson: Run `python sql_exerciser.py lesson {chapter_id}`")


# ---------------------------------------------------------------------------
# ExerciseRunner
# ---------------------------------------------------------------------------

class ExerciseRunner:
    """Runs SQL exercise tests via subprocess."""

    @staticmethod
    def _scan_todos(filepath: Path) -> list[tuple[int, str]]:
        """Scan a .sql file for lines containing -- TODO or -- FIXME."""
        todos: list[tuple[int, str]] = []
        if not filepath.exists():
            return todos
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    stripped = line.strip()
                    if "-- TODO" in stripped or "-- FIXME" in stripped:
                        todos.append((i, stripped))
        except OSError:
            pass
        return todos

    def run(self, exercise: dict[str, Any], display: Display) -> bool:
        """Run an exercise's tests. Returns True on pass, False on fail."""
        name = exercise.get("name", "unknown")
        title = exercise.get("title", "")
        exercise_path_str = exercise.get("path", "")
        test_path_str = exercise.get("test", "")

        exercise_file = BASE_DIR / exercise_path_str
        test_file = BASE_DIR / test_path_str

        if not exercise_file.exists():
            display.print_fail(name, [f"Exercise file not found: {exercise_path_str}"])
            return False

        if not test_file.exists():
            display.print_fail(name, [f"Test file not found: {test_path_str}"])
            return False

        # Scan for TODOs before running
        todos = self._scan_todos(exercise_file)
        if todos:
            display.print_todo_warning(todos)

        # Run the test file via subprocess
        try:
            result = subprocess.run(
                [sys.executable, str(test_file), "-v"],
                capture_output=True,
                text=True,
                timeout=15,
                cwd=str(BASE_DIR),
            )
        except subprocess.TimeoutExpired:
            display.print_fail(name, ["Tests timed out after 15 seconds."])
            self._print_suggestions(display, name, exercise)
            return False

        if result.returncode == 0:
            display.print_pass(name, title)
            return True
        else:
            errors = self._parse_errors(result.stderr)
            display.print_fail(name, errors)
            self._print_suggestions(display, name, exercise)
            return False

    @staticmethod
    def _parse_errors(stderr: str) -> list[str]:
        """Parse unittest verbose output into user-friendly error messages."""
        import re
        errors: list[str] = []
        blocks = re.split(r"={70}", stderr)
        for block in blocks:
            block = block.strip()
            if not block:
                continue
            header_match = re.match(r"(FAIL|ERROR): (\S+)", block)
            if not header_match:
                continue
            test_name = header_match.group(2)
            lines = block.strip().splitlines()
            detail = ""
            for line in reversed(lines):
                s = line.strip()
                if s and not s.startswith("File ") and not s.startswith("Traceback") and s != "-" * 70:
                    detail = s
                    break
            errors.append(f"  Test: {test_name}\n  {detail}")

        if not errors:
            lines = [l for l in stderr.strip().splitlines() if l.strip()]
            detail = "\n".join(lines[-10:]) if lines else "Tests failed (unknown reason)"
            errors = [detail]

        return errors

    def _print_suggestions(self, display: Display, name: str, exercise: dict[str, Any]) -> None:
        display.print_hint_suggestion(name)
        chapter_id = exercise.get("chapter_id", "")
        if chapter_id:
            display.print_lesson_suggestion(chapter_id)
        print()


# ---------------------------------------------------------------------------
# Watcher
# ---------------------------------------------------------------------------

class Watcher:
    """Polls exercise files for changes and re-runs tests automatically."""

    def __init__(self, poll_interval: float = 1.0) -> None:
        self._poll_interval = poll_interval

    def _get_mtime(self, filepath: Path) -> float:
        try:
            return filepath.stat().st_mtime
        except OSError:
            return 0.0

    def watch(self, registry: ExerciseRegistry, tracker: ProgressTracker,
              runner: ExerciseRunner, display: Display) -> None:
        exercise = registry.get_next_unsolved(tracker)
        if exercise is None:
            display.print_all_done()
            return

        name = exercise["name"]
        exercise_file = BASE_DIR / exercise.get("path", "")
        test_file = BASE_DIR / exercise.get("test", "")

        last_ex_mtime = self._get_mtime(exercise_file)
        last_test_mtime = self._get_mtime(test_file)

        self._clear_and_run(exercise, runner, display, tracker, registry)

        try:
            while True:
                time.sleep(self._poll_interval)

                if tracker.is_completed(name):
                    exercise = registry.get_next_unsolved(tracker)
                    if exercise is None:
                        display.print_all_done()
                        return
                    name = exercise["name"]
                    exercise_file = BASE_DIR / exercise.get("path", "")
                    test_file = BASE_DIR / exercise.get("test", "")
                    last_ex_mtime = self._get_mtime(exercise_file)
                    last_test_mtime = self._get_mtime(test_file)
                    self._clear_and_run(exercise, runner, display, tracker, registry)
                    continue

                cur_ex_mtime = self._get_mtime(exercise_file)
                cur_test_mtime = self._get_mtime(test_file)

                if cur_ex_mtime != last_ex_mtime or cur_test_mtime != last_test_mtime:
                    last_ex_mtime = cur_ex_mtime
                    last_test_mtime = cur_test_mtime
                    self._clear_and_run(exercise, runner, display, tracker, registry)

        except KeyboardInterrupt:
            print("\n  Stopped watching.")

    def _clear_and_run(self, exercise: dict[str, Any], runner: ExerciseRunner,
                       display: Display, tracker: ProgressTracker,
                       registry: ExerciseRegistry) -> None:
        os.system("cls" if sys.platform == "win32" else "clear")
        display.print_watching(exercise["name"])
        print()
        passed = runner.run(exercise, display)
        if passed:
            tracker.mark_completed(exercise["name"])
            nxt = registry.get_next_unsolved(tracker)
            if nxt:
                display.print_next_suggestion()
            else:
                display.print_all_done()
        total = registry.total_count()
        display.print_progress_bar(tracker.completed_count(), total)
        print()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sql_exerciser",
        description="A Rustlings-style SQL exerciser.",
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("next", help="Run the next unsolved exercise")

    run_p = sub.add_parser("run", help="Run a specific exercise")
    run_p.add_argument("name", help="Exercise name (e.g. ex01_select_all)")

    sub.add_parser("list", help="Show all exercises with completion status")

    hint_p = sub.add_parser("hint", help="Show progressive hints for an exercise")
    hint_p.add_argument("name", nargs="?", default=None,
                        help="Exercise name (defaults to next unsolved)")

    lesson_p = sub.add_parser("lesson", help="Display a chapter lesson")
    lesson_p.add_argument("chapter", help="Chapter number (e.g. 01 or 1)")

    sub.add_parser("verify", help="Run all exercises in order, stop at first failure")

    sub.add_parser("watch", help="Watch mode — auto-run on file changes")

    reset_p = sub.add_parser("reset", help="Reset progress for one or all exercises")
    reset_p.add_argument("name", nargs="?", default=None,
                         help="Exercise name to reset")
    reset_p.add_argument("--all", action="store_true",
                         help="Reset all progress")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    display = Display()
    tracker = ProgressTracker()
    registry = ExerciseRegistry()
    runner = ExerciseRunner()

    hint_levels: dict[str, int] = {}
    total = registry.total_count()

    if args.command == "next":
        exercise = registry.get_next_unsolved(tracker)
        if exercise is None:
            display.print_all_done()
            display.print_progress_bar(tracker.completed_count(), total)
            print()
            return
        passed = runner.run(exercise, display)
        if passed:
            tracker.mark_completed(exercise["name"])
            nxt = registry.get_next_unsolved(tracker)
            if nxt:
                display.print_next_suggestion()
            else:
                display.print_all_done()
        display.print_progress_bar(tracker.completed_count(), total)
        print()

    elif args.command == "run":
        exercise = registry.get_exercise(args.name)
        if exercise is None:
            print(display._c(Display.RED, f"  Exercise '{args.name}' not found."))
            sys.exit(1)
        passed = runner.run(exercise, display)
        if passed:
            tracker.mark_completed(exercise["name"])
            display.print_next_suggestion()
        display.print_progress_bar(tracker.completed_count(), total)
        print()

    elif args.command == "list":
        exercises = registry.all_exercises()
        chapters = registry.chapters()
        display.print_list(exercises, tracker, chapters)

    elif args.command == "hint":
        name = args.name
        if name is None:
            exercise = registry.get_next_unsolved(tracker)
            if exercise is None:
                display.print_all_done()
                return
            name = exercise["name"]
        else:
            exercise = registry.get_exercise(name)
        if exercise is None:
            print(display._c(Display.RED, f"  Exercise '{name}' not found."))
            sys.exit(1)
        hints = exercise.get("hints", [])
        level = hint_levels.get(name, 0)
        display.print_hint(hints, level)
        hint_levels[name] = level + 1

    elif args.command == "lesson":
        chapter_id = args.chapter.zfill(2)
        chapter = registry.get_chapter(chapter_id)
        if chapter is None:
            chapter = registry.get_chapter(args.chapter)
        if chapter is None:
            print(display._c(Display.RED, f"  Chapter '{args.chapter}' not found."))
            sys.exit(1)
        lesson_path = chapter.get("lesson", "")
        if not lesson_path:
            print(display._c(Display.RED, f"  No lesson defined for chapter '{args.chapter}'."))
            sys.exit(1)
        display.print_lesson(lesson_path)

    elif args.command == "verify":
        exercises = registry.all_exercises()
        for exercise in exercises:
            if tracker.is_completed(exercise["name"]):
                continue
            passed = runner.run(exercise, display)
            if passed:
                tracker.mark_completed(exercise["name"])
            else:
                display.print_progress_bar(tracker.completed_count(), total)
                print()
                sys.exit(1)
        display.print_all_done()
        display.print_progress_bar(tracker.completed_count(), total)
        print()

    elif args.command == "watch":
        watcher = Watcher()
        watcher.watch(registry, tracker, runner, display)

    elif args.command == "reset":
        if args.all:
            tracker.reset_all()
            print(display._c(Display.GREEN, "  All progress has been reset."))
        elif args.name:
            exercise = registry.get_exercise(args.name)
            if exercise is None:
                print(display._c(Display.RED, f"  Exercise '{args.name}' not found."))
                sys.exit(1)
            tracker.mark_incomplete(args.name)
            print(display._c(Display.GREEN, f"  Progress reset for '{args.name}'."))
        else:
            print(display._c(Display.RED, "  Specify an exercise name or use --all."))
            sys.exit(1)


if __name__ == "__main__":
    main()
