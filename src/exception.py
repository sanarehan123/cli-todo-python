"""
Custom exceptions for the Todo CLI App.

This module defines custom exception classes for specific error conditions
in the application.
"""


class TaskNotFoundError(Exception):
    """
    Raised when a task with a specified ID is not found in the task list.
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidInputError(Exception):
    """
    Raised when invalid input is provided to a function or method.
    """
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)