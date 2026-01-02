# Data Model: Todo CLI App

**Date**: 2026-01-03
**Feature**: Todo CLI App
**Branch**: 001-todo-cli-app

## Entities

### Task
Represents a single to-do item in the application.

**Fields**:
- `id` (int): Unique identifier for the task, auto-generated
- `description` (str): The task description provided by the user
- `completed` (bool): Status indicating whether the task is complete (default: False)

**Validation Rules**:
- `id` must be a positive integer
- `description` must not be empty or contain only whitespace
- `completed` must be a boolean value

**State Transitions**:
- `incomplete` → `completed`: When user toggles task status from incomplete to complete
- `completed` → `incomplete`: When user toggles task status from complete to incomplete

**Relationships**:
- Belongs to a TaskList (collection of tasks)

### TaskList
Represents the collection of all tasks in the application.

**Fields**:
- `tasks` (list): Collection of Task objects
- `next_id` (int): Counter for generating unique IDs for new tasks

**Operations**:
- Add a new Task to the list
- Retrieve a Task by ID
- Update a Task's description by ID
- Delete a Task by ID
- Toggle a Task's completion status by ID
- Get all Tasks

**Validation Rules**:
- Task IDs must be unique within the list
- No duplicate IDs allowed
- TaskList should not contain invalid Task objects

## Data Flow

### Creation Flow
1. User provides task description
2. Service generates next available ID
3. Task object is created with provided description, generated ID, and default completion status (False)
4. Task is added to TaskList

### Retrieval Flow
1. User requests to view all tasks or a specific task
2. Service retrieves Task(s) from TaskList by ID or returns all tasks
3. Data is formatted for CLI display

### Update Flow
1. User provides task ID and new description
2. Service validates that task exists and description is valid
3. Task description is updated in TaskList
4. Success/failure message is returned

### Deletion Flow
1. User provides task ID
2. Service validates that task exists
3. Task is removed from TaskList
4. Success/failure message is returned

### Toggle Flow
1. User provides task ID
2. Service validates that task exists
3. Task completion status is flipped in TaskList
4. Success/failure message is returned

## Storage Schema

### In-Memory Representation
```python
# Internal representation in the service
tasks: List[Dict[str, Union[int, str, bool]]] = [
    {
        "id": 1,
        "description": "Buy groceries",
        "completed": False
    },
    {
        "id": 2,
        "description": "Walk the dog",
        "completed": True
    }
]
next_id: int = 3  # Next ID to assign to a new task
```

### Task Object Structure
```python
class Task:
    id: int
    description: str
    completed: bool
```

## Constraints

1. **Uniqueness**: Each Task must have a unique ID within the TaskList
2. **Integrity**: Task descriptions cannot be empty or None
3. **Completeness**: All Tasks must have a defined completion status (True/False)
4. **Immutability**: Task IDs cannot be changed after creation
5. **Session Scope**: Data exists only in-memory during application runtime