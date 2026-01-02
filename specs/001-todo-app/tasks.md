---

description: "Task list for Phase 1 Todo App implementation"
---

# Tasks: Todo App Basic Features

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)
**Tests**: No automated tests required - manual console testing only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/todo_app/` at repository root
- Console entry point: `python -m src.todo_app.main`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/todo_app/ directory with __init__.py package file
- [X] T002 Create pyproject.toml with project metadata (name, version, python >= 3.13)

---

## Phase 2: Foundational (Models and Business Logic)

**Purpose**: Core Todo class and TodoManager that all user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 [P] Create Todo dataclass in src/todo_app/todo.py with fields: id (int), title (str), description (str), completed (bool)
- [X] T004 [P] Add type hints using typing module and docstrings to Todo class
- [X] T005 [P] Create TodoManager class in src/todo_app/todo.py with __init__, add_task, get_task, list_tasks, delete_task, update_task, toggle_complete methods

**Checkpoint**: Foundation ready - models and manager complete, user story implementation can begin

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Users can add a new task with title and optional description

**Independent Test**: User launches app, selects "Add Task", enters title "Test Task" and description "Test description", task appears in list with ID 1, [ ] status

### Implementation for User Story 1

- [X] T006 [US1] Implement add_task method in TodoManager (src/todo_app/todo.py) - auto-increment ID, validate title non-empty, store in list
- [X] T007 [US1] Add CLI handler in src/todo_app/main.py for "1. Add Task" menu option - prompt for title, prompt for description, call TodoManager.add_task, display confirmation with ID

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see all tasks with their status

**Independent Test**: User has 2 tasks, selects "View Tasks", sees "1. [ ] Task A - Desc A" and "2. [ ] Task B - Desc B"

### Implementation for User Story 2

- [X] T008 [US2] Implement list_tasks method in TodoManager (src/todo_app/todo.py) - return list sorted by ID
- [X] T009 [US2] Implement _format_task private method in TodoManager for display formatting "ID. [x] Title - Description" or "ID. [ ] Title - Description"
- [X] T010 [US2] Add CLI handler in src/todo_app/main.py for "2. View Tasks" menu option - call TodoManager.list_tasks, format and display each task, show "No tasks yet. Add one!" if empty

**Checkpoint**: User Stories 1 and 2 both functional - MVP complete

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P1)

**Goal**: Users can toggle task completion status by ID

**Independent Test**: User marks task 1 as complete, message "Task 1 marked as complete" shown, task shows [x] in list

### Implementation for User Story 3

- [X] T011 [US3] Implement toggle_complete method in TodoManager (src/todo_app/todo.py) - toggle completed bool, return success/failure
- [X] T012 [US3] Add CLI handler in src/todo_app/main.py for "3. Mark Task as Complete" menu option - prompt for task ID, call TodoManager.toggle_complete, display confirmation message ("marked as complete" or "marked as incomplete"), handle invalid ID with "Task not found", handle non-numeric input with "Please enter a valid number"

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Users can edit title and/or description of an existing task by ID

**Independent Test**: User updates description of task 1, title remains unchanged, description shows new value in list

### Implementation for User Story 4

- [X] T013 [US4] Implement update_task method in TodoManager (src/todo_app/todo.py) - update title and/or description fields, validate title non-empty if provided, return success/failure
- [X] T014 [US4] Add CLI handler in src/todo_app/main.py for "4. Update Task" menu option - prompt for task ID, ask "Update title? (y/n)", if yes prompt for new title, ask "Update description? (y/n)", if yes prompt for new description, call TodoManager.update_task, display "Task updated successfully", handle invalid ID with "Task not found"

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Users can remove a task by ID after confirmation

**Independent Test**: User deletes task 2, task no longer appears in list, remaining task retains its ID

### Implementation for User Story 5

- [X] T015 [US5] Implement delete_task method in TodoManager (src/todo_app/todo.py) - remove task from list by ID, return success/failure, preserve other task IDs
- [X] T016 [US5] Add CLI handler in src/todo_app/main.py for "5. Delete Task" menu option - prompt for task ID, display confirmation "Delete task X: Title? (y/n)", if yes call TodoManager.delete_task, display "Task deleted successfully", if no display "Deletion cancelled", handle invalid ID with "Task not found"

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Complete the menu loop and error handling integration

- [X] T017 [P] Create main() function in src/todo_app/main.py with while True menu loop displaying options 1-6 and Exit
- [X] T018 [P] Add input validation in main.py for menu selection (1-6 only), show error for invalid choice
- [X] T019 [P] Add exception handling in main.py for unexpected errors with user-friendly messages

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel after foundation
  - Or sequentially in priority order (US1 → US2 → US3 → US4 → US5)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational - No dependencies on other stories (uses list_tasks which works with any tasks)
- **User Story 3 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational - No dependencies on other stories

### Within Each User Story

- Manager method implementation (T003-T005) before CLI handlers
- CLI handler for each story after manager method is complete
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (T003, T004, T005)
- All Polish tasks marked [P] can run in parallel (T017, T018, T019)

---

## Implementation Strategy

### MVP First (User Stories 1 + 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Tasks)
5. **STOP and VALIDATE**: Test add and view functionality
6. Demo: Users can add tasks and view them

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Add task feature complete
3. Add User Story 2 → Test independently → View task feature complete
4. Add User Story 3 → Test independently → Mark complete feature complete
5. Add User Story 4 → Test independently → Update feature complete
6. Add User Story 5 → Test independently → Delete feature complete
7. Complete Phase 8 → Polish and menu loop complete

---

## Quick Reference: File Structure After Implementation

```
src/todo_app/
├── __init__.py          # Package marker
├── todo.py              # T003-T005, T008-T009, T011, T013, T015
│   ├── Todo             # Dataclass: id, title, description, completed
│   └── TodoManager      # Class: __init__, add_task, get_task, list_tasks,
│                        #         delete_task, update_task, toggle_complete
└── main.py              # T006-T007, T010, T012, T014, T016, T017-T019
    ├── main()           # Menu loop
    └── CLI handlers     # For each menu option (1-6)
```

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Manual testing: Run `python -m src.todo_app.main` and follow test scenarios from spec.md
