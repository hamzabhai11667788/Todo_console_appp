---
id: "001"
title: "Create Evolution of Todo Constitution"
stage: "constitution"
date: "2025-12-27"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "master"
user: "Hackathon participant"
command: "/sp.constitution"
labels: ["constitution", "spec-driven-development", "project-setup"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - ".specify/memory/constitution.md"
tests:
  - "null"
---

## Prompt

You are an expert in Spec-Driven Development using Claude Code and Spec-Kit Plus. I am building Phase 1 of the "Evolution of Todo" hackathon project: a simple in-memory Python console app for managing todos.

The app must implement these 5 basic features:
1. Add Task – Create new todo items with title and description.
2. Delete Task – Remove tasks from the list by ID.
3. Update Task – Modify existing task details (title or description) by ID.
4. View Task List – Display all tasks with status (complete/incomplete).
5. Mark as Complete – Toggle task completion status by ID.

Constraints:
- Use Python 3.13+ with UV for project management.
- Store tasks in memory (no database, use a list or dict).
- Follow clean code principles: modular structure, type hints, error handling, and proper project layout (e.g., src folder with main.py and todo.py).
- No manual code writing; generate via specs.
- Repo structure: Include constitution.md, specs/ folder (with history), src/ folder, README.md, and CLAUDE.md (with instructions for using Claude Code).

Generate a Markdown file named "sp.constitution.md" that serves as the Project Constitution. It should include:
- Project overview and goals.
- Guiding principles (e.g., simplicity, modularity, spec-driven only).
- Rules for development (e.g., refine specs until Claude generates correct code, use Spec-Kit Plus conventions).
- Standards for code (PEP 8, type hints with typing module).
- Feature scope limited to the 5 basics.
- How to handle user input (console-based, with a menu loop).

Output only the Markdown content for sp.constitution.md, ready to save in the repo.

## Response snapshot

Created `.specify/memory/constitution.md` with:
- 5 core principles: Spec-Driven Development, Simplicity First, Modular Architecture, Python Standards, Console-First UX
- Project Scope section with In Scope and Out of Scope items
- Repository Structure documentation
- Development Workflow section (Specification, Planning, Task Generation, Implementation phases)
- Governance section with amendment procedures and semantic versioning

## Outcome

- Impact: Project constitution established for Evolution of Todo hackathon project
- Files: `.specify/memory/constitution.md`
- Next prompts: Run `/sp.specify` to create feature specification
- Reflection: Constitution provides clear guidance for spec-driven development workflow

## Evaluation notes (flywheel)

- Failure modes observed: "null"
- Graders run and results (PASS/FAIL): "N/A"
- Prompt variant (if applicable): "null"
- Next experiment: "null"
