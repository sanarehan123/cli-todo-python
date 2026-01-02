<!--
SYNC IMPACT REPORT:
Version change: 1.0.0 → 1.1.0
Modified principles: Added specific principles for Todo CLI App
Added sections: Technology constraints, Quality standards, Development workflow
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending review
Follow-up TODOs: None
-->
# Todo CLI App Constitution

## Core Principles

### I. Clean Architecture (NON-NEGOTIABLE)
Every component must follow clean architecture principles with clear separation of concerns: entities (Task class), services (business logic), and CLI interface. No tight coupling between layers; each layer should be independently testable and replaceable.

### II. Technology Constraints (NON-NEGOTIABLE)
Use Python 3.13 or higher with standard library only; no external dependencies. Store tasks in-memory using Python data structures (lists/dicts) only; no file persistence, databases, or external storage. This ensures simplicity and portability.

### III. Development Rules (NON-NEGOTIABLE)
Follow spec-driven development: Specs → Plan → Tasks → Implementation. All code must be AI-generated with no manual edits. Implement comprehensive error handling for invalid inputs (e.g., non-existent task IDs). Prioritize readability, modularity, and testability.

### IV. Quality Standards (NON-NEGOTIABLE)
Code must be PEP 8 compliant with proper documentation. Handle all edge cases including empty task lists and invalid commands. Application must run in terminal with intuitive menu-driven interface. Include unit tests for all core functions.

### V. Scope Constraints (NON-NEGOTIABLE)
Focus exclusively on CLI functionality; no GUI, web interface, or persistent storage implementations. The application is console-based only with in-memory task management. This ensures focused development on core functionality.

### VI. Test-First Development (NON-NEGOTIABLE)
All features must have unit tests before implementation. TDD approach required: Tests written → Test approval → Tests fail → Then implement. Red-Green-Refactor cycle strictly enforced for all code changes.

## Additional Constraints

Technology Stack Requirements:
- Python 3.13 or higher
- Standard library only (no external packages)
- In-memory data structures only
- Console/terminal interface only

Testing Requirements:
- Unit tests for all business logic functions
- Error handling verification for invalid inputs
- CLI interface functionality tests
- Edge case validation (empty lists, invalid IDs)

## Development Workflow

Spec-Driven Process:
1. Create feature specifications before implementation
2. Develop architectural plans based on specs
3. Generate testable tasks from plans
4. Implement following the task list
5. All changes must reference code precisely with line numbers
6. Maintain smallest viable diffs; no unrelated code modifications

Code Review Standards:
- All PRs must verify compliance with constitution
- Code must follow clean architecture principles
- Error handling must be validated
- PEP 8 compliance required
- Test coverage verification mandatory

## Governance

This constitution supersedes all other development practices. All development activities must comply with these principles. Amendments require explicit documentation and approval process. All pull requests and code reviews must verify constitution compliance. Code complexity must be justified with clear rationale. Breaking changes require proper migration planning.

**Version**: 1.1.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03