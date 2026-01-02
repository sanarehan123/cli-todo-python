# Quickstart Guide: Todo CLI App

**Date**: 2026-01-03
**Feature**: Todo CLI App
**Branch**: 001-todo-cli-app

## Getting Started

### Prerequisites
- Python 3.13 or higher
- No additional dependencies required (uses only standard library)

### Running the Application

1. **Clone or navigate to the project directory**
   ```bash
   cd path/to/todo-cli-app
   ```

2. **Run the main application**
   ```bash
   python src/main.py
   ```

3. **The application will start with a menu interface:**
   ```
   Todo CLI App
   ============
   1. Add Task
   2. View Tasks
   3. Update Task
   4. Delete Task
   5. Toggle Task Status
   0. Exit
   ```

### Basic Usage

#### Adding a Task
1. Select option `1` from the menu
2. Enter your task description when prompted
3. The application will assign a unique ID and mark the task as incomplete
4. You'll see a confirmation message

#### Viewing Tasks
1. Select option `2` from the menu
2. All tasks will be displayed with their ID, description, and completion status
3. If no tasks exist, a message will indicate this

#### Updating a Task
1. Select option `3` from the menu
2. Enter the ID of the task you want to update
3. Enter the new description for the task
4. The task description will be updated

#### Deleting a Task
1. Select option `4` from the menu
2. Enter the ID of the task you want to delete
3. The task will be removed from the list

#### Toggling Task Status
1. Select option `5` from the menu
2. Enter the ID of the task you want to toggle
3. The completion status will be flipped (complete ↔ incomplete)

#### Exiting the Application
- Select option `0` from the menu to exit the application

### Error Handling

The application handles various error conditions:
- Invalid menu options will show an error message and return to the main menu
- Non-existent task IDs will show an appropriate error message
- Empty task descriptions will be rejected with an error message
- Invalid input types (e.g., letters when numbers expected) will be handled gracefully

### Project Structure

```
src/
├── task.py              # Task entity definition
├── service.py           # Business logic (add, view, update, delete, toggle)
├── exception.py         # Custom exceptions (e.g., TaskNotFoundError)
└── main.py              # CLI entry point and menu interface

tests/
├── test_task.py         # Unit tests for Task entity
├── test_service.py      # Unit tests for service functions
└── test_main.py         # Integration tests for CLI interface
```

### Running Tests

To run the unit tests:
```bash
python -m unittest discover tests/
```

### Development Notes

- All data is stored in-memory only and will be lost when the application exits
- Task IDs are automatically generated and incremented starting from 1
- The application validates all user inputs to prevent errors
- Custom exceptions are used for specific error conditions