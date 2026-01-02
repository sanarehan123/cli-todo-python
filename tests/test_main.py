"""
Integration tests for the main CLI functionality.

This module contains tests for the CLI menu integration in the Todo CLI App.
"""

import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.service import TaskService
from src.main import display_menu, get_user_choice, add_task_cli, view_tasks_cli, update_task_cli, delete_task_cli, toggle_task_status_cli


class TestMainCLI(unittest.TestCase):
    """
    Test cases for the main CLI functions.
    """

    def setUp(self):
        """
        Set up a fresh TaskService instance for each test.
        """
        self.service = TaskService()

    def test_display_menu_outputs_correctly(self):
        """
        Test that display_menu function outputs the correct menu.
        """
        # Capture the output of display_menu
        import sys
        from io import StringIO

        captured_output = StringIO()
        # Temporarily redirect stdout
        original_stdout = sys.stdout
        sys.stdout = captured_output

        try:
            display_menu()
            output = captured_output.getvalue()

            # Check that menu items are in the output
            self.assertIn("Todo CLI App", output)
            self.assertIn("1. Add Task", output)
            self.assertIn("2. View Tasks", output)
            self.assertIn("3. Update Task", output)
            self.assertIn("4. Delete Task", output)
            self.assertIn("5. Toggle Task Status", output)
            self.assertIn("0. Exit", output)
        finally:
            # Restore stdout
            sys.stdout = original_stdout

    @patch('builtins.input', return_value='1')
    def test_get_user_choice_valid_input(self, mock_input):
        """
        Test that get_user_choice returns the correct choice for valid input.
        """
        choice = get_user_choice()
        self.assertEqual(choice, 1)

    @patch('builtins.input', side_effect=['invalid', '2'])
    def test_get_user_choice_invalid_then_valid_input(self, mock_input):
        """
        Test that get_user_choice handles invalid input and accepts valid input.
        """
        choice = get_user_choice()
        self.assertEqual(choice, 2)

    def test_add_task_cli_valid_input(self):
        """
        Test that add_task_cli adds a task when given valid input.
        """
        with patch('builtins.input', return_value='Test task'):
            initial_count = len(self.service.view_tasks())
            add_task_cli(self.service)
            final_count = len(self.service.view_tasks())

            self.assertEqual(final_count, initial_count + 1)

    def test_view_tasks_cli_with_tasks(self):
        """
        Test that view_tasks_cli displays tasks correctly.
        """
        # Add a task first
        self.service.add_task("Test task")

        # Capture the output of view_tasks_cli
        import sys
        from io import StringIO

        captured_output = StringIO()
        original_stdout = sys.stdout
        sys.stdout = captured_output

        try:
            view_tasks_cli(self.service)
            output = captured_output.getvalue()

            # Check that the task is displayed
            self.assertIn("Test task", output)
        finally:
            sys.stdout = original_stdout


if __name__ == '__main__':
    unittest.main()