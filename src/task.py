"""
Task entity definition for the Todo CLI App.

This module defines the Task data class that represents a single to-do item
with an ID, description, and completion status.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single to-do item in the application.

    Attributes:
        id (int): Unique identifier for the task
        description (str): The task description provided by the user
        completed (bool): Status indicating whether the task is complete
    """
    id: int
    description: str
    completed: bool = False

    def __str__(self) -> str:
        """
        Return a string representation of the task.

        Returns:
            str: Formatted string showing task ID, status, and description
        """
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.description}"