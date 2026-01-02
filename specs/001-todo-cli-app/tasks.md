---
description: "Task list for Todo CLI App implementation"
---

# Tasks: Todo CLI App

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/ and tests/
- [X] T002 [P] Create .gitignore for Python project with __pycache__, .venv, .pyc patterns
- [X] T003 [P] Create src directory structure with task.py, service.py, exception.py, main.py files

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Define Task entity with id, description, completed fields in src/task.py
- [X] T005 Define custom exceptions TaskNotFoundError and InvalidInputError in src/exception.py
- [X] T006 [P] Create in-memory storage structure in service.py for task management
- [X] T007 [P] Implement ID generation logic in service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their to-do list with automatic ID assignment

**Independent Test**: User can enter a task description and see it added to their list with a unique ID that appears as incomplete

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T008 [P] [US1] Unit test for add_task function in tests/test_service.py
- [X] T009 [P] [US1] Test validation for empty task descriptions in tests/test_service.py

### Implementation for User Story 1

- [X] T010 [US1] Implement add_task function in src/service.py with validation
- [X] T011 [US1] Add CLI interface for adding tasks in src/main.py
- [X] T012 [US1] Implement error handling for empty descriptions in src/service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks with their status to see what they need to do

**Independent Test**: User can see a list of all tasks with their IDs, descriptions, and completion status displayed in a clear format

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T013 [P] [US2] Unit test for view_tasks function in tests/test_service.py
- [X] T014 [P] [US2] Test for empty task list scenario in tests/test_service.py

### Implementation for User Story 2

- [X] T015 [US2] Implement view_tasks function in src/service.py
- [X] T016 [US2] Add CLI interface for viewing tasks in src/main.py
- [X] T017 [US2] Format task display with ID, description, and status in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Description (Priority: P2)

**Goal**: Enable users to update the description of their tasks to refine what they need to do

**Independent Test**: User can select a task by ID and change its description while keeping other attributes unchanged

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T018 [P] [US3] Unit test for update_task function in tests/test_service.py
- [X] T019 [P] [US3] Test for invalid task ID in tests/test_service.py

### Implementation for User Story 3

- [X] T020 [US3] Implement update_task function in src/service.py
- [X] T021 [US3] Add CLI interface for updating tasks in src/main.py
- [X] T022 [US3] Implement validation for task existence in src/service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Enable users to remove tasks from their list to keep it clean and relevant

**Independent Test**: User can select a task by ID and remove it from the list permanently

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T023 [P] [US4] Unit test for delete_task function in tests/test_service.py
- [X] T024 [P] [US4] Test for deleting non-existent task in tests/test_service.py

### Implementation for User Story 4

- [X] T025 [US4] Implement delete_task function in src/service.py
- [X] T026 [US4] Add CLI interface for deleting tasks in src/main.py
- [X] T027 [US4] Implement validation for task existence in src/service.py

---

## Phase 7: User Story 5 - Toggle Task Completion Status (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track their progress

**Independent Test**: User can select a task by ID and toggle its completion status from incomplete to complete or vice versa

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T028 [P] [US5] Unit test for toggle_task_status function in tests/test_service.py
- [X] T029 [P] [US5] Test for toggling non-existent task in tests/test_service.py

### Implementation for User Story 5

- [X] T030 [US5] Implement toggle_task_status function in src/service.py
- [X] T031 [US5] Add CLI interface for toggling task status in src/main.py
- [X] T032 [US5] Implement validation for task existence in src/service.py

---

## Phase 8: CLI Menu Integration (Priority: P1)

**Goal**: Integrate all task functions into a cohesive menu-driven interface

**Independent Test**: User can navigate the menu and access all task functions through numbered options

### Tests for CLI Menu (OPTIONAL - only if tests requested) ⚠️

- [X] T033 [P] [US6] Integration test for CLI menu functionality in tests/test_main.py

### Implementation for CLI Menu

- [X] T034 [US6] Implement main menu loop in src/main.py with options 1-5 and 0 for exit
- [X] T035 [US6] Add input validation for menu selections in src/main.py
- [X] T036 [US6] Implement graceful exit functionality in src/main.py

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T037 [P] Add docstrings to all functions in src/task.py, src/service.py, src/exception.py, src/main.py
- [X] T038 [P] Add comments for complex logic in src/service.py
- [X] T039 Add error handling for invalid user inputs across all CLI functions
- [X] T040 [P] Add unit tests for exception handling in tests/test_service.py
- [X] T041 Run quickstart.md validation to ensure all functionality works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 6 (P1)**: Depends on US1-US5 implementation to integrate all functions

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for add_task function in tests/test_service.py"
Task: "Test validation for empty task descriptions in tests/test_service.py"

# Launch implementation tasks for User Story 1:
Task: "Implement add_task function in src/service.py with validation"
Task: "Add CLI interface for adding tasks in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence