---
id: 0003
title: Generate Todo CLI Tasks
stage: tasks
date: 2026-01-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-todo-cli-app
branch: 001-todo-cli-app
user: unknown
command: /sp.tasks
labels: ["tasks", "todo-app", "implementation", "planning"]
links:
  spec: specs/001-todo-cli-app/spec.md
  plan: specs/001-todo-cli-app/plan.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-cli-app/tasks.md
tests:
 - none
---

## Prompt

Tasks for Phase-1 Todo CLI App

Task 1: Define Task Entity
 - Create task.py with Task class or dataclass (id, description, completed).

Task 2: Implement Service Layer
 - Create service.py.
 - Add functions: add_task(desc), view_tasks(), update_task(id, new_desc), delete_task(id), toggle_complete(id).
 - Use global list for storage.
 - Handle ID generation and validation.

Task 3: Custom Exceptions
 - Create exception.py with TaskNotFoundError, InvalidInputError.

Task 4: CLI Main
 - Create main.py.
 - Import service.
 - Implement menu loop with input handling.
 - Call service functions based on choice.

Task 5: Unit Tests
 - Create tests/test_service.py.
 - Test each service function with edge cases (e.g., empty list, invalid ID).

Task 6: .gitignore and Setup
 - Create .gitignore for Python (e.g., ignore __pycache__, .venv).

Task 7: Validation and Polish
 - Ensure all code adheres to constitution.
 - Add docstrings and comments.

Priority: Sequential, start with entities, then service, then CLI.

## Response snapshot

Created comprehensive task list for Todo CLI App implementation with 40 specific tasks organized by user stories and phases. Tasks follow the required format with checkboxes, IDs, story labels, and file paths. Includes setup, foundational, user story, and polish phases with dependencies and parallel execution opportunities.

## Outcome

- ✅ Impact: Created complete task list with 40 specific implementation tasks organized by user stories
- 🧪 Tests: none
- 📁 Files: specs/001-todo-cli-app/tasks.md
- 🔁 Next prompts: /sp.implement to execute the tasks
- 🧠 Reflection: Tasks are properly formatted with story labels and organized in logical phases for incremental delivery

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All tasks follow required format with checkboxes, IDs, and file paths
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Validate task execution with actual implementation