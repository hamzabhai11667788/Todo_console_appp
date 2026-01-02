"""Todo application models and business logic.

This module contains the Todo dataclass and TodoManager class
for managing todo items in memory.

Implements specs/001-todo-app/spec.md
"""

from dataclasses import dataclass
from typing import Literal


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier, auto-incremented starting from 1.
        title: Task title, required and non-empty.
        description: Optional task description, defaults to empty string.
        completed: Completion status, defaults to False.
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __str__(self) -> str:
        """Return formatted string representation for display."""
        status = "x" if self.completed else " "
        return f"{self.id}. [{status}] {self.title} - {self.description}"


class TodoManager:
    """Manages a collection of Todo items in memory.

    Provides CRUD operations for todo items with auto-incrementing IDs.
    """

    def __init__(self) -> None:
        """Initialize an empty task list with ID counter starting at 1."""
        self._tasks: list[Todo] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> int:
        """Add a new task with auto-generated ID.

        Args:
            title: Required task title (non-empty).
            description: Optional task description.

        Returns:
            The auto-generated ID for the new task.

        Raises:
            ValueError: If title is empty or whitespace only.
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        task = Todo(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            completed=False,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task.id

    def get_task(self, task_id: int) -> Todo | None:
        """Find a task by its ID.

        Args:
            task_id: The ID of the task to find.

        Returns:
            The Todo object if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def list_tasks(self) -> list[Todo]:
        """Return all tasks sorted by ID (creation order).

        Returns:
            List of all tasks, sorted by ID.
        """
        return sorted(self._tasks, key=lambda t: t.id)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if task was found and deleted, False if not found.
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None,
    ) -> bool:
        """Update task title and/or description.

        Args:
            task_id: The ID of the task to update.
            title: New title (if provided), must be non-empty.
            description: New description (if provided).

        Returns:
            True if task was found and updated, False if not found.

        Raises:
            ValueError: If new title is provided but empty.
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True

    def toggle_complete(self, task_id: int) -> bool:
        """Toggle task completion status.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            True if task was found and toggled, False if not found.
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        task.completed = not task.completed
        return True
