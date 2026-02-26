#!/usr/bin/env python3
"""
OOP Exerciser — Web UI (FastAPI backend).

Usage:
    pip install fastapi uvicorn jinja2
    python web.py

Then open http://127.0.0.1:8000
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

# Reuse core classes from CLI runner
from oop_exerciser import BASE_DIR, ExerciseRegistry, ProgressTracker

app = FastAPI(title="OOP Exerciser")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

registry = ExerciseRegistry()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def fresh_tracker() -> ProgressTracker:
    """New tracker each call so we always read latest progress.json from disk."""
    return ProgressTracker()


def scan_todos(filepath: Path) -> list[dict[str, Any]]:
    """Return list of {line, text} for TODO/FIXME markers."""
    todos: list[dict[str, Any]] = []
    if not filepath.exists():
        return todos
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                stripped = line.strip()
                if "# TODO" in stripped or "# FIXME" in stripped:
                    todos.append({"line": i, "text": stripped})
    except OSError:
        pass
    return todos


def parse_unittest_errors(stderr: str) -> list[dict[str, str]]:
    """Parse verbose unittest output into structured error dicts."""
    errors: list[dict[str, str]] = []
    # Match lines like "FAIL: test_name (module.Class)" or "ERROR: test_name ..."
    blocks = re.split(r"={70}", stderr)
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        # Look for FAIL/ERROR header
        header_match = re.match(r"(FAIL|ERROR): (\S+)", block)
        if not header_match:
            continue
        kind = header_match.group(1)
        test_name = header_match.group(2)
        # Extract the last meaningful line (assertion message)
        lines = block.strip().splitlines()
        detail = ""
        for line in reversed(lines):
            s = line.strip()
            if s and not s.startswith("File ") and not s.startswith("Traceback") and s != "-" * 70:
                detail = s
                break
        errors.append({"test": test_name, "kind": kind, "detail": detail})
    return errors


def run_exercise_tests(exercise: dict[str, Any]) -> dict[str, Any]:
    """Run the exercise's test file via subprocess and return structured results."""
    exercise_path = BASE_DIR / exercise["path"]
    test_path = BASE_DIR / exercise["test"]

    if not exercise_path.exists():
        return {"passed": False, "errors": [{"test": "", "kind": "ERROR", "detail": f"Exercise file not found: {exercise['path']}"}], "todos": []}
    if not test_path.exists():
        return {"passed": False, "errors": [{"test": "", "kind": "ERROR", "detail": f"Test file not found: {exercise['test']}"}], "todos": []}

    todos = scan_todos(exercise_path)

    # PYTHONPATH must include the exercise's parent dir for bare imports
    # e.g. "from ex01_first_class import Dog"
    exercise_dir = str(exercise_path.parent)
    import os as _os
    env = {**_os.environ, "PYTHONPATH": exercise_dir}

    try:
        # Run the test file directly as a script (each has unittest.main())
        # using -v flag via unittest's own discovery to get verbose output
        result = subprocess.run(
            [sys.executable, str(test_path), "-v"],
            capture_output=True,
            text=True,
            timeout=15,
            cwd=str(BASE_DIR),
            env=env,
        )
    except subprocess.TimeoutExpired:
        return {
            "passed": False,
            "errors": [{"test": "", "kind": "TIMEOUT", "detail": "Tests timed out after 15 seconds (possible infinite loop)"}],
            "todos": todos,
        }

    # unittest prints results to stderr
    output = result.stderr or ""
    passed = result.returncode == 0

    errors = [] if passed else parse_unittest_errors(output)
    # If we couldn't parse structured errors, include raw output
    if not passed and not errors:
        # Get the last few meaningful lines
        lines = [l for l in output.strip().splitlines() if l.strip()]
        detail = "\n".join(lines[-10:]) if lines else "Tests failed (unknown reason)"
        errors = [{"test": "", "kind": "FAIL", "detail": detail}]

    return {"passed": passed, "errors": errors, "todos": todos, "output": output}


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/exercises")
async def api_exercises():
    """All exercises grouped by chapter, with completion status."""
    tracker = fresh_tracker()
    chapters_out: list[dict[str, Any]] = []

    for ch in registry.chapters():
        ch_exercises = []
        for ex in ch.get("exercises", []):
            ch_exercises.append({
                "name": ex["name"],
                "title": ex.get("title", ""),
                "completed": tracker.is_completed(ex["name"]),
            })
        chapters_out.append({
            "id": ch["id"],
            "title": ch.get("title", ""),
            "lesson": ch.get("lesson", ""),
            "exercises": ch_exercises,
        })

    total = registry.total_count()
    completed = tracker.completed_count()
    return {"chapters": chapters_out, "completed": completed, "total": total}


@app.get("/api/exercise/{name}")
async def api_exercise(name: str):
    """Single exercise detail: code, hints, chapter info."""
    exercise = registry.get_exercise(name)
    if not exercise:
        return JSONResponse({"error": f"Exercise '{name}' not found"}, status_code=404)

    exercise_path = BASE_DIR / exercise["path"]
    code = ""
    if exercise_path.exists():
        code = exercise_path.read_text(encoding="utf-8")

    tracker = fresh_tracker()

    # Find next exercise
    exercises = registry.all_exercises()
    next_name = None
    for i, ex in enumerate(exercises):
        if ex["name"] == name and i + 1 < len(exercises):
            next_name = exercises[i + 1]["name"]
            break

    return {
        "name": exercise["name"],
        "title": exercise.get("title", ""),
        "code": code,
        "hints": exercise.get("hints", []),
        "chapter_id": exercise.get("chapter_id", ""),
        "chapter_title": exercise.get("chapter_title", ""),
        "lesson": exercise.get("lesson", ""),
        "completed": tracker.is_completed(name),
        "next": next_name,
    }


@app.get("/api/lesson/{chapter_id}")
async def api_lesson(chapter_id: str):
    """Raw lesson markdown for a chapter."""
    chapter = registry.get_chapter(chapter_id)
    if not chapter:
        return JSONResponse({"error": f"Chapter '{chapter_id}' not found"}, status_code=404)

    lesson_path = BASE_DIR / chapter.get("lesson", "")
    if not lesson_path.exists():
        return JSONResponse({"error": "Lesson file not found"}, status_code=404)

    content = lesson_path.read_text(encoding="utf-8")
    return {"chapter_id": chapter_id, "title": chapter.get("title", ""), "markdown": content}


class RunRequest(BaseModel):
    code: str


@app.post("/api/exercise/{name}/run")
async def api_run(name: str, body: RunRequest):
    """Save code to file, run tests, return results."""
    exercise = registry.get_exercise(name)
    if not exercise:
        return JSONResponse({"error": f"Exercise '{name}' not found"}, status_code=404)

    # Write code to the actual exercise file (keeps CLI and web in sync)
    exercise_path = BASE_DIR / exercise["path"]
    exercise_path.parent.mkdir(parents=True, exist_ok=True)
    exercise_path.write_text(body.code, encoding="utf-8")

    # Run tests
    result = run_exercise_tests(exercise)

    tracker = fresh_tracker()
    if result["passed"]:
        tracker.mark_completed(name)

    # Find next exercise
    exercises = registry.all_exercises()
    next_name = None
    for i, ex in enumerate(exercises):
        if ex["name"] == name and i + 1 < len(exercises):
            next_name = exercises[i + 1]["name"]
            break

    return {
        "passed": result["passed"],
        "errors": result["errors"],
        "todos": result["todos"],
        "next": next_name,
        "completed": tracker.completed_count(),
        "total": registry.total_count(),
    }


class ResetRequest(BaseModel):
    name: str | None = None


@app.post("/api/progress/reset")
async def api_reset(body: ResetRequest):
    """Reset progress for one exercise or all."""
    tracker = fresh_tracker()
    if body.name:
        exercise = registry.get_exercise(body.name)
        if not exercise:
            return JSONResponse({"error": f"Exercise '{body.name}' not found"}, status_code=404)
        tracker.mark_incomplete(body.name)
    else:
        tracker.reset_all()
    return {"ok": True, "completed": tracker.completed_count(), "total": registry.total_count()}


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    print("Starting OOP Exerciser Web UI at http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000)
