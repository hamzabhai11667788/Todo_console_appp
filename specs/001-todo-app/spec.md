# Feature Specification: Todo App Basic Features

**Feature Branch**: `001-todo-app`
**Created**: 2025-12-27
**Status**: Draft
**Input**: User description: "Phase 1 of the Hackathon II 'Evolution of Todo' project: a simple in-memory Python console todo application with 5 basic features: Add Task, Delete Task, Update Task, View Task List, Mark as Complete."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add New Task (Priority: P1)

As a user, I want to add a new task with a title and optional description so that I can record things I need to do.

**Why this priority**: Creating tasks is the foundational feature - without it, the application has no purpose. All other features depend on having tasks to operate on.

**Independent Test**: User can launch the app, select "Add Task", enter a title and description, and see the task appear in the task list with a unique ID and incomplete status.

**Acceptance Scenarios**:

1. **Given** the user has no tasks, **When** they add a task with title "Buy groceries" and description "Milk, eggs, bread", **Then** the task is saved with ID 1, title "Buy groceries", description "Milk, eggs, bread", and incomplete status.

2. **Given** the user has three existing tasks, **When** they add a new task, **Then** the task receives ID 4 (incremental) and is added to the in-memory list.

3. **Given** the user is prompted for a title, **When** they enter an empty string or only whitespace, **Then** the system shows an error message and reprompts for a valid title.

4. **Given** the user is prompted for a description, **When** they enter nothing (press Enter), **Then** the description is stored as an empty string.

---

### User Story 2 - View All Tasks (Priority: P1)

As a user, I want to see all my tasks so I know what I need to accomplish.

**Why this priority**: Users need visibility into their task list to plan their work. This is the primary way users understand the current state of their tasks.

**Independent Test**: User can view the task list and see all previously added tasks displayed with their ID, title, description, and completion status.

**Acceptance Scenarios**:

1. **Given** the user has added three tasks, **When** they view the task list, **Then** all three tasks are displayed in order by ID, each showing the format "ID. [x] Title - Description" or "ID. [ ] Title - Description".

2. **Given** the user has no tasks, **When** they view the task list, **Then** the message "No tasks yet. Add one!" is displayed.

3. **Given** the user has completed some tasks and has incomplete tasks, **When** they view the task list, **Then** completed tasks show "[x]" and incomplete tasks show "[ ]" in the display format.

---

### User Story 3 - Mark Task as Complete (Priority: P1)

As a user, I want to mark a task as done so I can track my progress.

**Why this priority**: Completing tasks is the core value proposition - users need to mark tasks as done to feel accomplishment and clear their mental load.

**Independent Test**: User can select a task by ID and toggle its completion status, with the system confirming the action and showing the updated status in the task list.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 1 and incomplete status, **When** the user marks it as complete, **Then** the task status changes to complete and the message "Task 1 marked as complete" is shown.

2. **Given** a task exists with ID 1 and complete status, **When** the user marks it as complete (toggle), **Then** the task status changes to incomplete and the message "Task 1 marked as incomplete" is shown.

3. **Given** the user enters an invalid ID (e.g., 99), **When** attempting to mark it complete, **Then** the message "Task not found" is displayed.

4. **Given** the user enters a non-integer (e.g., "abc"), **When** attempting to mark a task complete, **Then** the message "Please enter a valid number" is displayed.

---

### User Story 4 - Update Task Details (Priority: P2)

As a user, I want to edit the title or description of an existing task so I can correct mistakes or add more information.

**Why this priority**: Users may need to refine task details after creation. This is important for maintaining accurate task information but is secondary to task creation and completion.

**Independent Test**: User can select a task by ID, choose which fields to update, and see only those fields changed while others remain the same.

**Acceptance Scenarios**:

1. **Given** a task exists with title "Buy groceries" and description "Milk", **When** the user updates only the description to "Milk and eggs", **Then** the title remains "Buy groceries" and the description updates to "Milk and eggs".

2. **Given** a task exists, **When** the user chooses not to update the title (answers "n" to "Update title?"), **Then** the title remains unchanged.

3. **Given** a task exists, **When** the user enters an empty new title, **Then** the system shows an error and does not update the title.

4. **Given** the user enters an invalid task ID, **When** attempting to update, **Then** the message "Task not found" is displayed.

---

### User Story 5 - Delete Task (Priority: P2)

As a user, I want to remove a task I no longer need so I can keep my list focused.

**Why this priority**: Deleting obsolete tasks helps users maintain a relevant task list. It's important but less critical than core task management features.

**Independent Test**: User can select a task by ID, confirm deletion, and the task no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** a task with ID 2 exists, **When** the user deletes it, **Then** the task is removed from the in-memory list and no longer appears in the task list.

2. **Given** a task with ID 2 and title "Call mom" exists, **When** the user is asked to confirm deletion "Delete task 2: Call mom? (y/n)" and answers "n", **Then** the task remains in the list and the message "Deletion cancelled" is shown.

3. **Given** the user enters an invalid ID, **When** attempting to delete, **Then** the message "Task not found" is displayed.

4. **Given** multiple tasks exist, **When** a task is deleted, **Then** remaining tasks retain their original IDs (no re-indexing).

---

### Edge Cases

- Empty input for title when adding a task → reprompt with error message
- Invalid task ID for any operation → display "Task not found"
- Non-numeric input when a number is expected → display "Please enter a valid number"
- Confirmation declined for deletion → show "Deletion cancelled", task preserved
- Empty title provided for update → reprompt with error, existing value preserved
- Application restart → all data is lost (in-memory storage only)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add new tasks with a required title and optional description.
- **FR-002**: System MUST auto-generate incremental integer IDs starting from 1 for each new task.
- **FR-003**: System MUST store all tasks in memory using a list data structure.
- **FR-004**: System MUST display all tasks sorted by ID (creation order) with the format "ID. [x] Title - Description" or "ID. [ ] Title - Description".
- **FR-005**: System MUST display "No tasks yet. Add one!" when the task list is empty.
- **FR-006**: System MUST allow users to mark any task as complete or incomplete by ID (toggle behavior).
- **FR-007**: System MUST allow users to update only the title, only the description, or both fields of an existing task by ID.
- **FR-008**: System MUST require user confirmation before deleting a task.
- **FR-009**: System MUST validate all user inputs and provide meaningful error messages.
- **FR-010**: System MUST preserve existing task IDs even when tasks are deleted (no re-indexing).

### Key Entities

- **Task**: Represents a todo item with the following attributes:
  - `id`: Integer, unique identifier auto-generated sequentially
  - `title`: String, required, non-empty
  - `description`: String, optional, defaults to empty string
  - `completed`: Boolean, defaults to False

- **TaskList**: Manages a collection of Task objects with methods for:
  - Adding a new task
  - Finding a task by ID
  - Listing all tasks
  - Deleting a task by ID
  - Updating task fields

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 30 seconds from app launch.
- **SC-002**: All task operations (add, view, update, delete, complete) complete within 2 seconds of user input.
- **SC-003**: 100% of valid user inputs result in the expected behavior (task created/updated/deleted/marked complete).
- **SC-004**: Users can view their complete task list within 3 seconds of selecting the view option.
- **SC-005**: Error messages are displayed immediately (within 1 second) for invalid inputs.
- **SC-006**: Task IDs remain consistent and unique throughout the application session.
