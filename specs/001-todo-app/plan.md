# Implementation Plan: Todo App Basic Features

**Branch**: `001-todo-app` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-app/spec.md`

## Summary

This plan outlines the implementation of a simple in-memory Python console todo application with 5 basic features: Add Task, Delete Task, Update Task, View Task List, and Mark as Complete. The application uses a Todo class to represent individual tasks and a TodoManager class to handle all CRUD operations. Development follows spec-driven methodology with no manual code writing - all code is generated from specifications.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (typing module for type hints)
**Storage**: In-memory list (no database)
**Testing**: Manual console testing (no automated tests for Phase 1)
**Target Platform**: Console/terminal (cross-platform Python)
**Project Type**: Single CLI application
**Performance Goals**: Sub-second response for all operations (SC-002: <2 seconds)
**Constraints**: No external dependencies, in-memory storage only, no persistence
**Scale/Scope**: Single user, single session, up to ~1000 tasks (limited by memory)

## Constitution Check

*GATE: Must pass before proceeding to implementation*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. Spec-Driven Development | All code generated from specs, no manual writing | PASS |
| II. Simplicity First | In-memory only, console interface, no extra features | PASS |
| III. Modular Architecture | Separate CLI (main.py) from business logic (todo.py) | PASS |
| IV. Python Standards | PEP 8 compliance, type hints, docstrings | PASS |
| V. Console-First UX | Menu-driven loop, clear options, error handling | PASS |

All constitutional gates pass. No violations detected.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-app/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature specification (/sp.specify output)
├── data-model.md        # Entity definitions and relationships
├── quickstart.md        # Running the application
└── tasks.md             # Implementation tasks (/sp.tasks command)
```

### Source Code (repository root)

```text
evolution-of-todo/
├── .specify/
├── specs/
├── src/
│   └── todo_app/
│       ├── __init__.py
│       ├── todo.py      # Todo class and TodoManager class
│       └── main.py      # Console interface and menu loop
├── README.md
├── CLAUDE.md
└── pyproject.toml
```

**Structure Decision**: Single Python project with src/todo_app/ package structure. The todo.py module contains all business logic (models and manager), while main.py contains only the CLI presentation layer. This separation ensures clean architecture and testability.

## Development Phases

### Phase 1: Project Setup

1. Initialize Python project with UV
2. Create pyproject.toml with project metadata
3. Set up src/todo_app/ package structure
4. Verify Python 3.13+ compatibility

### Phase 2: Define Models

1. Create Todo dataclass with fields: id, title, description, completed
2. Add type hints using typing module
3. Add docstrings for all methods
4. Create TodoManager class with task list initialization

### Phase 3: Implement Manager Methods

1. add_task(title: str, description: str) -> int
2. get_task(task_id: int) -> Todo | None
3. list_tasks() -> list[Todo]
4. delete_task(task_id: int) -> bool
5. update_task(task_id: int, title: str | None, description: str | None) -> bool
6. toggle_complete(task_id: int) -> bool

### Phase 4: Build Console UI

1. Create main() function with menu loop
2. Implement menu options 1-5 for each feature
3. Add input prompting for all user inputs
4. Add display formatting for task list

### Phase 5: Error Handling

1. Validate task ID inputs (must be positive integers)
2. Handle invalid task IDs gracefully
3. Validate title inputs (non-empty)
4. Handle unexpected exceptions with user-friendly messages

## Data Model

### Entity: Todo

Represents a single todo item stored in memory.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| id | int | Yes | Auto-increment | Unique identifier, starts at 1 |
| title | str | Yes | None | Task title, non-empty |
| description | str | No | "" | Optional task description |
| completed | bool | No | False | Completion status |

### Entity: TodoManager

Manages a collection of Todo objects in memory.

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| __init__ | None | None | Initializes empty task list, next_id=1 |
| add_task | title: str, description: str | int | Creates task, returns new ID |
| get_task | task_id: int | Todo \| None | Finds task by ID |
| list_tasks | None | list[Todo] | Returns all tasks sorted by ID |
| delete_task | task_id: int | bool | Removes task, returns success |
| update_task | task_id: int, title: str \| None, description: str \| None | bool | Updates fields, returns success |
| toggle_complete | task_id: int | bool | Toggles status, returns success |

## Spec-Kit Plus Integration

### Feature Spec References

Each feature has its own specification file in the feature directory:

```
specs/001-todo-app/
├── spec.md              # Master feature specification
└── features/            # Feature-specific details (future phases)
    ├── add-task.md
    ├── delete-task.md
    ├── update-task.md
    ├── view-tasks.md
    └── mark-complete.md
```

### Spec References in Code

Implementation code references specs via comments:

```python
# Implements: specs/001-todo-app/spec.md
# User Story: Add New Task (Priority: P1)
# FR-001: System MUST allow users to add new tasks
```

### Development Workflow Integration

1. **Specification**: User describes feature → /sp.specify creates spec.md
2. **Planning**: Architect reviews → /sp.plan creates plan.md and data-model.md
3. **Tasks**: Developer generates → /sp.tasks creates tasks.md
4. **Implementation**: /sp.implement executes tasks from tasks.md
5. **Verification**: Manual testing per acceptance scenarios in spec.md

## Testing Approach

### Phase 1: Manual Console Testing

No automated tests required. Testing is performed by:

1. Launching the application: `python -m src.todo_app.main`
2. Executing each menu option in sequence
3. Verifying output matches acceptance scenarios from spec.md
4. Testing edge cases:
   - Empty title input
   - Invalid task ID
   - Non-numeric input
   - Deletion confirmation decline

### Test Scenarios by User Story

| User Story | Test Actions | Expected Result |
|------------|--------------|-----------------|
| Add Task | Enter title "Test", description "" | Task 1 created with [ ] status |
| Add Task | Enter empty title | Error message, reprompt |
| View Tasks | With 0 tasks | "No tasks yet. Add one!" |
| View Tasks | With 2 tasks | Both displayed with correct format |
| Mark Complete | Toggle ID 1 | Message "Task 1 marked as complete" |
| Mark Complete | Toggle ID 99 | "Task not found" |
| Update Task | Update description only | Title unchanged, description updated |
| Delete Task | Confirm deletion | Task removed from list |
| Delete Task | Decline confirmation | Task preserved |

## Complexity Tracking

> No constitutional violations detected. Simpler alternatives considered and rejected where relevant.

| Decision | Why This Approach | Simpler Alternative Rejected |
|----------|-------------------|------------------------------|
| Separate todo.py and main.py | Clean separation of concerns, enables future testing | Single file - would mix business logic with UI |
| Todo dataclass with type hints | Python best practices, self-documenting | Plain dict - less clear, no type safety |
| TodoManager class | Encapsulates all operations, easy to extend | Global functions - harder to test, namespace pollution |

## Quickstart

Once implemented, run the application:

```bash
# Using UV
uv run python -m src.todo_app.main

# Or using Python directly
python -m src.todo_app.main
```

The menu will display:

```
=== Todo App ===
1. Add Task
2. View Tasks
3. Mark Task as Complete
4. Update Task
5. Delete Task
6. Exit

Enter your choice:
```

## Next Steps

1. Run `/sp.tasks` to generate implementation task list
2. Execute tasks in order using `/sp.implement`
3. Manually test each feature per acceptance scenarios in spec.md
4. Verify all success criteria are met
