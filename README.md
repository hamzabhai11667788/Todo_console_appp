# Evolution of Todo - A simple in-memory console todo application

A Phase 1 hackathon project implementing a todo management console app using Python 3.13+ and UV.

## Features

- **Add Task** - Create new tasks with title and optional description
- **View Tasks** - Display all tasks with completion status
- **Mark Complete** - Toggle task completion status
- **Update Task** - Edit task title and/or description
- **Delete Task** - Remove tasks (with confirmation)

## Quickstart

### Prerequisites

- Python 3.13 or higher
- [UV](https://docs.astral.sh/uv/) package manager

### Setup

```bash
# Create virtual environment
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate

# On Linux/macOS:
source .venv/bin/activate

# Run the application
uv run python -m src.todo_app.main
```

### Running

```bash
# Run with UV
uv run python -m src.todo_app.main

# Or activate venv and run directly
.venv\Scripts\activate
python -m src.todo_app.main
```

## Project Structure

```
evolution-of-todo/
├── src/todo_app/
│   ├── __init__.py
│   ├── todo.py         # Todo class and TodoManager class
│   └── main.py         # Console interface
├── specs/              # Spec-Kit Plus design documents
│   └── 001-todo-app/
│       ├── spec.md     # Feature specification
│       ├── plan.md     # Implementation plan
│       └── tasks.md    # Task list
├── .specify/           # Spec-Kit Plus templates and scripts
├── pyproject.toml
└── README.md
```

## Development

This project follows Spec-Driven Development (SDD) methodology:

1. **Specification** (`/sp.specify`) - Define feature requirements
2. **Planning** (`/sp.plan`) - Create implementation architecture
3. **Tasks** (`/sp.tasks`) - Generate implementation task list
4. **Implementation** (`/sp.implement`) - Execute tasks and build

See `specs/001-todo-app/` for complete design documentation.
