<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (new constitution)
- Added principles: 5 core principles defined
- Added sections: Project Scope, Development Workflow
- Templates requiring updates: None (templates align with constitution)
- Follow-up TODOs: None
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development

All code MUST be generated from specifications. No manual code writing is permitted. The workflow is:
1. Define feature in spec.md
2. Create implementation plan in plan.md
3. Generate task list in tasks.md
4. Implement via /sp.implement command

Rationale: Ensures traceability, reproducibility, and quality through systematic specification.

### II. Simplicity First

The application MUST remain a simple in-memory todo manager. Scope is strictly limited to:
- Adding, deleting, updating, viewing, and completing tasks
- In-memory storage (no database)
- Console-based interface

Rationale: Avoid feature creep. YAGNI (You Aren't Gonna Need It) principles apply strictly.

### III. Modular Architecture

Code MUST follow clean architecture principles:
- Separate concerns: CLI interface in main.py, business logic in todo.py
- Type hints required for all function signatures
- Error handling with meaningful messages
- Pure functions where possible (no hidden side effects)

Rationale: Maintainability and testability require clear boundaries between layers.

### IV. Python Standards

All code MUST comply with:
- PEP 8 style guidelines
- Type hints using the typing module
- Docstrings for public functions and classes
- Type-safe operations (no implicit type coercion)

Rationale: Readability and maintainability through consistent, well-documented code.

### V. Console-First UX

User interaction MUST be menu-driven in a continuous loop:
- Clear numbered menu options
- Input validation with helpful error messages
- Graceful handling of invalid choices
- Visual feedback for all operations

Rationale: Simple, predictable interaction model for a CLI tool.

## Project Scope

### In Scope

- Create new todo items with title and description
- Remove tasks by ID
- Modify existing task details by ID
- Display all tasks with completion status
- Toggle task completion status by ID

### Out of Scope

- Database persistence (in-memory only)
- Tags, categories, or filtering
- Multiple lists or projects
- Due dates or reminders
- Import/export functionality
- Data backup or sync

### Repository Structure

```
evolution-of-todo/
├── .specify/
│   ├── memory/
│   │   └── constitution.md
│   ├── templates/
│   └── scripts/
├── specs/
├── src/
│   ├── main.py
│   └── todo.py
├── README.md
├── CLAUDE.md
└── pyproject.toml
```

## Development Workflow

### Specification Phase

1. User provides feature description
2. Run `/sp.specify` to create spec.md
3. Review and refine until spec is complete and unambiguous

### Planning Phase

1. Run `/sp.plan` to create implementation plan
2. Document technical decisions
3. Identify dependencies and constraints

### Task Generation Phase

1. Run `/sp.tasks` to generate task list
2. Tasks are ordered by dependency and priority
3. Each task is independently testable

### Implementation Phase

1. Run `/sp.implement` to execute tasks
2. Follow Red-Green-Refactor cycle if tests are included
3. Commit after each logical group of changes

### Review and Refine

- Specifications may require multiple refinement cycles
- Claude generates code from specs; unclear specs lead to incorrect code
- When code is incorrect, the spec must be clarified first

## Governance

This constitution supersedes all other development practices. Amendments require:

1. Documentation of proposed changes
2. Review for consistency with existing principles
3. Version increment per semantic versioning rules:
   - MAJOR: Backward-incompatible governance changes
   - MINOR: New principles or materially expanded guidance
   - PATCH: Clarifications, wording fixes, typo corrections

Compliance verification is required for all pull requests.

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
