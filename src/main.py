"""
Main CLI interface for the Todo CLI App.

This module provides a command-line interface for users to interact with
the task management system.
"""

from .service import TaskService
from .exception import InvalidInputError, TaskNotFoundError


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\nTodo CLI App")
    print("===========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("0. Exit")
    print()


def get_user_choice():
    """
    Get and validate the user's menu choice.

    Returns:
        int: The user's menu choice (0-5)
    """
    while True:
        try:
            choice = int(input("Enter your choice (0-5): "))
            if 0 <= choice <= 5:
                return choice
            else:
                print("Invalid choice. Please enter a number between 0 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def add_task_cli(service: TaskService):
    """
    Handle the CLI interface for adding a new task.

    Args:
        service (TaskService): The task service instance
    """
    try:
        description = input("Enter task description: ").strip()
        task = service.add_task(description)
        print(f"Task added successfully with ID: {task.id}")
    except InvalidInputError as e:
        print(f"Error: {e.message}")


def view_tasks_cli(service: TaskService):
    """
    Handle the CLI interface for viewing all tasks.

    Args:
        service (TaskService): The task service instance
    """
    tasks = service.view_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print("\nTasks:")
        for task in tasks:
            print(task)


def update_task_cli(service: TaskService):
    """
    Handle the CLI interface for updating a task.

    Args:
        service (TaskService): The task service instance
    """
    try:
        task_id = int(input("Enter task ID to update: "))
        description = input("Enter new description: ").strip()
        task = service.update_task(task_id, description)
        print(f"Task {task.id} updated successfully.")
    except ValueError:
        print("Error: Task ID must be a number.")
    except TaskNotFoundError as e:
        print(f"Error: {e}")
    except InvalidInputError as e:
        print(f"Error: {e.message}")


def delete_task_cli(service: TaskService):
    """
    Handle the CLI interface for deleting a task.

    Args:
        service (TaskService): The task service instance
    """
    try:
        task_id = int(input("Enter task ID to delete: "))
        service.delete_task(task_id)
        print(f"Task {task_id} deleted successfully.")
    except ValueError:
        print("Error: Task ID must be a number.")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def toggle_task_status_cli(service: TaskService):
    """
    Handle the CLI interface for toggling a task's status.

    Args:
        service (TaskService): The task service instance
    """
    try:
        task_id = int(input("Enter task ID to toggle: "))
        task = service.toggle_task_status(task_id)
        status = "completed" if task.completed else "incomplete"
        print(f"Task {task.id} is now {status}.")
    except ValueError:
        print("Error: Task ID must be a number.")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def main():
    """
    Main function to run the Todo CLI App.
    """
    service = TaskService()

    print("Welcome to Todo CLI App!")

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            add_task_cli(service)
        elif choice == 2:
            view_tasks_cli(service)
        elif choice == 3:
            update_task_cli(service)
        elif choice == 4:
            delete_task_cli(service)
        elif choice == 5:
            toggle_task_status_cli(service)
        elif choice == 0:
            print("Thank you for using Todo CLI App. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()