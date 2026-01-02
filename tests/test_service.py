"""
Unit tests for the TaskService class.

This module contains tests for all service functions in the Todo CLI App.
"""

import unittest
from src.service import TaskService
from src.exception import InvalidInputError, TaskNotFoundError


class TestTaskService(unittest.TestCase):
    """
    Test cases for the TaskService class.
    """

    def setUp(self):
        """
        Set up a fresh TaskService instance for each test.
        """
        self.service = TaskService()

    def test_add_task_with_valid_description(self):
        """
        Test that add_task creates a task with a valid description.
        """
        task = self.service.add_task("Test task description")

        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test task description")
        self.assertFalse(task.completed)

    def test_add_task_assigns_unique_ids(self):
        """
        Test that consecutive tasks receive unique IDs.
        """
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)

    def test_add_task_with_empty_description_raises_error(self):
        """
        Test that add_task raises InvalidInputError for empty description.
        """
        with self.assertRaises(InvalidInputError):
            self.service.add_task("")

    def test_add_task_with_whitespace_only_description_raises_error(self):
        """
        Test that add_task raises InvalidInputError for whitespace-only description.
        """
        with self.assertRaises(InvalidInputError):
            self.service.add_task("   ")

    def test_add_task_strips_whitespace_from_description(self):
        """
        Test that add_task strips leading and trailing whitespace from descriptions.
        """
        task = self.service.add_task("  Test task with spaces  ")

        self.assertEqual(task.description, "Test task with spaces")

    def test_view_tasks_returns_empty_list_initially(self):
        """
        Test that view_tasks returns an empty list when no tasks exist.
        """
        tasks = self.service.view_tasks()

        self.assertEqual(len(tasks), 0)

    def test_view_tasks_returns_added_tasks(self):
        """
        Test that view_tasks returns all added tasks.
        """
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")
        tasks = self.service.view_tasks()

        self.assertEqual(len(tasks), 2)
        self.assertIn(task1, tasks)
        self.assertIn(task2, tasks)

    def test_update_task_with_valid_input(self):
        """
        Test that update_task updates the description of an existing task.
        """
        task = self.service.add_task("Original description")
        updated_task = self.service.update_task(task.id, "Updated description")

        self.assertEqual(updated_task.id, task.id)
        self.assertEqual(updated_task.description, "Updated description")
        self.assertFalse(updated_task.completed)

    def test_update_task_with_invalid_id_raises_error(self):
        """
        Test that update_task raises TaskNotFoundError for invalid task ID.
        """
        with self.assertRaises(TaskNotFoundError):
            self.service.update_task(999, "New description")

    def test_update_task_with_empty_description_raises_error(self):
        """
        Test that update_task raises InvalidInputError for empty description.
        """
        task = self.service.add_task("Original description")
        with self.assertRaises(InvalidInputError):
            self.service.update_task(task.id, "")

    def test_update_task_with_whitespace_only_description_raises_error(self):
        """
        Test that update_task raises InvalidInputError for whitespace-only description.
        """
        task = self.service.add_task("Original description")
        with self.assertRaises(InvalidInputError):
            self.service.update_task(task.id, "   ")

    def test_delete_task_with_valid_id(self):
        """
        Test that delete_task removes the task with the given ID.
        """
        task = self.service.add_task("Task to delete")
        initial_tasks = self.service.view_tasks()
        self.assertEqual(len(initial_tasks), 1)

        result = self.service.delete_task(task.id)
        self.assertTrue(result)

        final_tasks = self.service.view_tasks()
        self.assertEqual(len(final_tasks), 0)

    def test_delete_task_with_invalid_id_raises_error(self):
        """
        Test that delete_task raises TaskNotFoundError for invalid task ID.
        """
        with self.assertRaises(TaskNotFoundError):
            self.service.delete_task(999)

    def test_toggle_task_status_changes_completion_status(self):
        """
        Test that toggle_task_status changes the completion status of a task.
        """
        task = self.service.add_task("Task to toggle")
        self.assertFalse(task.completed)

        toggled_task = self.service.toggle_task_status(task.id)
        self.assertTrue(toggled_task.completed)

        toggled_task2 = self.service.toggle_task_status(task.id)
        self.assertFalse(toggled_task2.completed)

    def test_toggle_task_status_with_invalid_id_raises_error(self):
        """
        Test that toggle_task_status raises TaskNotFoundError for invalid task ID.
        """
        with self.assertRaises(TaskNotFoundError):
            self.service.toggle_task_status(999)


if __name__ == '__main__':
    unittest.main()