"""Console interface for the Todo application.

Provides a menu-driven interface for managing todo items.
Run with: python -m src.todo_app.main

Implements specs/001-todo-app/spec.md
"""

from typing import NoReturn

from todo import TodoManager


def main() -> None:
    """Run the todo application with menu loop."""
    manager = TodoManager()

    while True:
        print_menu()
        choice = get_menu_choice()

        try:
            if choice == 1:
                handle_add_task(manager)
            elif choice == 2:
                handle_view_tasks(manager)
            elif choice == 3:
                handle_mark_complete(manager)
            elif choice == 4:
                handle_update_task(manager)
            elif choice == 5:
                handle_delete_task(manager)
            elif choice == 6:
                print("Goodbye!")
                break
        except Exception as e:
            print(f"An error occurred: {e}")


def print_menu() -> None:
    """Display the main menu."""
    print()
    print("=== Todo App ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    print()


def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        The validated menu choice (1-6).

    Raises:
        ValueError: If input is not a valid integer.
    """
    while True:
        choice = input("Enter your choice: ").strip()
        try:
            num = int(choice)
            if 1 <= num <= 6:
                return num
            print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Please enter a valid number.")


def get_task_id(prompt: str = "Enter task ID: ") -> int:
    """Get and validate a task ID from user.

    Args:
        prompt: The prompt to display.

    Returns:
        The validated task ID.

    Raises:
        ValueError: If input is not a valid positive integer.
    """
    while True:
        try:
            task_id = int(input(prompt).strip())
            if task_id > 0:
                return task_id
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")


def handle_add_task(manager: TodoManager) -> None:
    """Handle the Add Task menu option."""
    print("\n--- Add Task ---")

    # Get title with validation
    while True:
        title = input("Enter title: ").strip()
        if title:
            break
        print("Title cannot be empty. Please try again.")

    # Get description (optional)
    description = input("Enter description (optional): ").strip()

    task_id = manager.add_task(title, description)
    print(f"Task added successfully (ID: {task_id})")


def handle_view_tasks(manager: TodoManager) -> None:
    """Handle the View Tasks menu option."""
    print("\n--- Task List ---")

    tasks = manager.list_tasks()

    if not tasks:
        print("No tasks yet. Add one!")
        return

    for task in tasks:
        status = "x" if task.completed else " "
        print(f"{task.id}. [{status}] {task.title} - {task.description}")


def handle_mark_complete(manager: TodoManager) -> None:
    """Handle the Mark Complete menu option."""
    print("\n--- Mark Task as Complete ---")

    task_id = get_task_id()

    success = manager.toggle_complete(task_id)
    if success:
        task = manager.get_task(task_id)
        if task and task.completed:
            print(f"Task {task_id} marked as complete")
        else:
            print(f"Task {task_id} marked as incomplete")
    else:
        print("Task not found")


def handle_update_task(manager: TodoManager) -> None:
    """Handle the Update Task menu option."""
    print("\n--- Update Task ---")

    task_id = get_task_id()

    # Check if task exists
    task = manager.get_task(task_id)
    if task is None:
        print("Task not found")
        return

    # Ask about title update
    update_title = input("Update title? (y/n): ").strip().lower()
    new_title: str | None = None
    if update_title == "y":
        while True:
            title = input("Enter new title: ").strip()
            if title:
                new_title = title
                break
            print("Title cannot be empty.")

    # Ask about description update
    update_desc = input("Update description? (y/n): ").strip().lower()
    new_description: str | None = None
    if update_desc == "y":
        new_description = input("Enter new description: ").strip()

    # Perform update
    try:
        success = manager.update_task(task_id, new_title, new_description)
        if success:
            print("Task updated successfully")
        else:
            print("Task not found")
    except ValueError as e:
        print(f"Error: {e}")


def handle_delete_task(manager: TodoManager) -> None:
    """Handle the Delete Task menu option."""
    print("\n--- Delete Task ---")

    task_id = get_task_id()

    # Check if task exists
    task = manager.get_task(task_id)
    if task is None:
        print("Task not found")
        return

    # Confirm deletion
    confirm = input(f"Delete task {task_id}: {task.title}? (y/n): ").strip().lower()

    if confirm == "y":
        success = manager.delete_task(task_id)
        if success:
            print("Task deleted successfully")
        else:
            print("Task not found")
    else:
        print("Deletion cancelled")


if __name__ == "__main__":
    main()
