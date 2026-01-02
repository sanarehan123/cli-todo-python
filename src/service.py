"""
Service layer for the Todo CLI App.

This module contains business logic for task management including
adding, viewing, updating, deleting, and toggling task completion status.
"""

from typing import List, Optional
from .task import Task
from .exception import TaskNotFoundError, InvalidInputError


class TaskService:
    """
    Service class that handles all task-related business logic.

    Manages an in-memory collection of tasks with methods for
    creating, retrieving, updating, and deleting tasks.
    """

    def __init__(self):
        """
        Initialize the task service with an empty task list and ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def _get_next_id(self) -> int:
        """
        Generate and return the next available task ID.

        Returns:
            int: The next available ID for a new task
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, description: str) -> Task:
        """
        Add a new task with the given description.

        Args:
            description (str): The task description

        Returns:
            Task: The newly created task object

        Raises:
            InvalidInputError: If the description is empty or contains only whitespace
        """
        if not description or not description.strip():
            raise InvalidInputError("Task description cannot be empty or contain only whitespace")

        task_id = self._get_next_id()
        task = Task(id=task_id, description=description.strip(), completed=False)
        self._tasks.append(task)
        return task

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(task_id)

    def view_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List[Task]: A list of all tasks in the system
        """
        return self._tasks.copy()

    def update_task(self, task_id: int, new_description: str) -> Task:
        """
        Update the description of an existing task.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description for the task

        Returns:
            Task: The updated task object

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            InvalidInputError: If the new description is empty or contains only whitespace
        """
        if not new_description or not new_description.strip():
            raise InvalidInputError("Task description cannot be empty or contain only whitespace")

        task = self.get_task_by_id(task_id)
        task.description = new_description.strip()
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was successfully deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)
        return True

    def toggle_task_status(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The task with toggled completion status

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task