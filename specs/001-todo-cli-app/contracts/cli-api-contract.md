# CLI API Contract: Todo CLI App

**Date**: 2026-01-03
**Feature**: Todo CLI App
**Branch**: 001-todo-cli-app

## Overview

This contract defines the CLI interface operations for the Todo CLI App. All operations are accessed through a menu-driven interface with numeric options.

## Operations

### 1. Add Task
**Menu Option**: 1
**Description**: Add a new task to the list
**Input**: Task description string
**Output**: Success message with assigned task ID
**Error Cases**:
- Empty description → Error message
- System errors → Appropriate error message

**Flow**:
1. User selects option 1
2. System prompts for task description
3. User enters description
4. System creates task with next available ID
5. System returns success message with task ID

### 2. View Tasks
**Menu Option**: 2
**Description**: Display all tasks with ID, description, and status
**Input**: None
**Output**: Formatted list of all tasks or "No tasks found" message
**Error Cases**: None

**Flow**:
1. User selects option 2
2. System retrieves all tasks
3. System formats and displays tasks in a readable format

### 3. Update Task
**Menu Option**: 3
**Description**: Update the description of an existing task
**Input**: Task ID (int), new description (string)
**Output**: Success message or error message
**Error Cases**:
- Invalid task ID → Error message
- Empty description → Error message
- System errors → Appropriate error message

**Flow**:
1. User selects option 3
2. System prompts for task ID
3. User enters task ID
4. System prompts for new description
5. User enters new description
6. System updates task
7. System returns success or error message

### 4. Delete Task
**Menu Option**: 4
**Description**: Remove a task from the list
**Input**: Task ID (int)
**Output**: Success message or error message
**Error Cases**:
- Invalid task ID → Error message
- System errors → Appropriate error message

**Flow**:
1. User selects option 4
2. System prompts for task ID
3. User enters task ID
4. System deletes task
5. System returns success or error message

### 5. Toggle Task Status
**Menu Option**: 5
**Description**: Toggle the completion status of a task
**Input**: Task ID (int)
**Output**: Success message or error message
**Error Cases**:
- Invalid task ID → Error message
- System errors → Appropriate error message

**Flow**:
1. User selects option 5
2. System prompts for task ID
3. User enters task ID
4. System toggles task status
5. System returns success or error message

### 0. Exit
**Menu Option**: 0
**Description**: Exit the application
**Input**: None
**Output**: Application terminates
**Error Cases**: None

**Flow**:
1. User selects option 0
2. Application terminates gracefully

## Data Models

### Task
```
{
  "id": int,
  "description": string,
  "completed": boolean
}
```

### Response Format
```
{
  "status": "success" | "error",
  "message": string,
  "data": optional (depends on operation)
}
```

## Error Handling

All operations follow consistent error handling:
- Invalid inputs result in user-friendly error messages
- Non-existent task IDs result in "Task not found" messages
- Empty descriptions result in "Description cannot be empty" messages
- System errors result in appropriate error messages