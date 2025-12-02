<img width="1552" height="964" alt="image" src="https://github.com/user-attachments/assets/80c501d0-78b7-49cc-bd7b-e08d0431d25f" /><img width="1596" height="1212" alt="image" src="https://github.com/user-attachments/assets/52b9d3f2-fe71-44a0-bd19-d93b6295e80b" />/sp.constitution:
# Simple Calculator Constitution

## Core Principles

### I. Correctness (NON-NEGOTIABLE)
The calculator must return mathematically correct results for all supported operations. Precision issues (floating point) must be handled or documented explicitly. Incorrect math is a critical failure.

### II. Simplicity (KISS)
The interface and implementation should remain simple and focused on the core requirements. Avoid unnecessary features or complex architectural patterns that do not directly serve the user's goal of performing simple calculations.

### III. Robustness
The system must handle errors (e.g., division by zero, invalid input) gracefully. It must never crash or exit unexpectedly. Meaningful error messages must be provided to the user.

### IV. Testability
All operations must be covered by automated unit tests. No code is considered "done" without passing tests that verify both success and failure cases (e.g., valid addition vs. division by zero).

## Governance

### Amendment Process
This constitution is the supreme document for the project. Amendments require:
1.  A clear rationale documented in the commit or PR.
2.  A version bump in this file.
3.  A review of dependent templates to ensure consistency.

### Versioning Policy
We follow Semantic Versioning for this constitution:
*   **MAJOR**: Removal or redefinition of core principles.
*   **MINOR**: Addition of new principles or significant guidance.
*   **PATCH**: Clarifications, typos, or non-semantic changes.

**Version**: 1.0.0 | **Ratified**: 2025-12-01 | **Last Amended**: 2025-12-01

########################################################################################


/sp.specify:
# Feature Specification: Simple Calculator

**Feature Branch**: `001-simple-calculator`  
**Created**: 2025-12-01  
**Status**: Draft  
**Input**: User description: "build specifications for simple calculator and define which UI will be use to experience the calculator? and input and output results, that should be numbers."
**Update**: Switched from CLI to Streamlit Web UI per user request.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Perform Basic Arithmetic (Priority: P1)

As a user, I want to perform basic addition, subtraction, multiplication, and division operations via a web interface so that I can calculate simple math problems visually.

**Why this priority**: This is the core functionality of the calculator. Without this, the tool has no value.

**Independent Test**: Can be fully tested by launching the Streamlit app, entering "5" and "3" into input fields, selecting "+", and verifying "8" is displayed on the page.

**Acceptance Scenarios**:

1. **Given** the calculator web page is loaded, **When** I enter "10" and "5", and select "Add", **Then** the system displays "Result: 15".
2. **Given** the calculator web page is loaded, **When** I enter "10" and "5", and select "Subtract", **Then** the system displays "Result: 5".
3. **Given** the calculator web page is loaded, **When** I enter "10" and "5", and select "Multiply", **Then** the system displays "Result: 50".
4. **Given** the calculator web page is loaded, **When** I enter "10" and "5", and select "Divide", **Then** the system displays "Result: 2".

---

### User Story 2 - Handle Mathematical Errors (Priority: P2)

As a user, I want to be informed when an operation is mathematically impossible (like division by zero) so that I understand why a result cannot be produced.

**Why this priority**: Ensures robustness and correctness (Constitution Principle I & III). Prevents crashes.

**Independent Test**: Can be tested by attempting to divide by zero in the UI and checking for a specific error message element.

**Acceptance Scenarios**:

1. **Given** the calculator web page is loaded, **When** I enter "10" and "0", and select "Divide", **Then** the system displays an error message "Error: Division by zero is not allowed".

---

### User Story 3 - Input Validation (Priority: P3)

As a user, I want the interface to restrict or validate inputs so that I don't accidentally try to calculate text.

**Why this priority**: Improves user experience and system robustness.

**Independent Test**: Can be tested by attempting to type "abc" into the numeric input field (should be prevented by UI or show error).

**Acceptance Scenarios**:

1. **Given** the calculator input field, **When** I try to type "abc", **Then** the field should either not accept the characters OR the system should display "Please enter a valid number".

### Edge Cases

- What happens when the result is too large (overflow)? System should display an overflow error or Infinity.
- What happens when inputs are very small decimals? System should handle floating point arithmetic with standard precision.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST provide a Web User Interface (UI) using Streamlit.
- **FR-002**: The system MUST provide distinct input fields for two numbers.
- **FR-003**: The system MUST provide controls (buttons or dropdown) to select the operation: Addition (+), Subtraction (-), Multiplication (*), Division (/).
- **FR-004**: The system MUST display the result dynamically or upon button press on the same page.
- **FR-005**: The system MUST handle division by zero by displaying a readable error message in the UI.
- **FR-006**: The system MUST use numeric input widgets to minimize invalid text input.

### Key Entities

- **Calculation**: Represents a single operation with two operands, an operator, and a result.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of valid mathematical operations return the correct result displayed on the web page.
- **SC-002**: Application startup time (local server) is under 3 seconds.
- **SC-003**: 100% of division-by-zero attempts result in a UI error message, not a stack trace/crash.
- **SC-004**: Users can perform a simple calculation (e.g., 2+2) in under 5 seconds.
#########################################################################################


/sp.plan:
# Implementation Plan: Simple Calculator

**Branch**: `001-simple-calculator` | **Date**: 2025-12-01 | **Spec**: [specs/001-simple-calculator/spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-simple-calculator/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a web-based simple calculator using **Streamlit** and **Python**. The app will support basic arithmetic (+, -, *, /) with error handling for division by zero. The architecture separates the core math logic (pure Python) from the UI (Streamlit) to ensure testability.

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: Streamlit (UI)
**Storage**: N/A (In-memory ephemeral state)
**Testing**: pytest (Unit testing for logic)
**Target Platform**: Local Web Browser (via Streamlit server)
**Project Type**: Web Application (Streamlit)
**Performance Goals**: Startup < 3s, Calculation < 100ms
**Constraints**: Simple UI, Robust error handling
**Scale/Scope**: Single user, local execution

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Correctness**: ✅ Pure Python math functions will ensure standard floating-point correctness.
- **Simplicity**: ✅ Streamlit chosen specifically for its simplicity over React/Angular.
- **Robustness**: ✅ Explicit error handling for division by zero defined in design.
- **Testability**: ✅ Architecture splits `src/calculator.py` (testable) from `src/app.py` (UI).

## Project Structure

### Documentation (this feature)

```text
specs/001-simple-calculator/
├── plan.md              # This file
├── research.md          # Technology selection
├── data-model.md        # Entity definitions
├── quickstart.md        # Run instructions
├── contracts/           # API definitions
│   └── calculator_api.md
└── tasks.md             # (Created next step)
```

### Source Code (repository root)

```text
src/
├── calculator.py        # Core logic (Pure Python)
└── app.py              # Streamlit UI entry point

tests/
├── unit/
│   └── test_calculator.py # Unit tests for logic
```

**Structure Decision**: Single project structure with flat `src/` for simplicity.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None      | N/A        | N/A                                 |
###########################################################################################


/sp.tasks:
description: "Task list for Simple Calculator"
---

# Tasks: Simple Calculator

**Input**: Design documents from `/specs/001-simple-calculator/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included to ensure the "Testability" principle (Constitution IV) is met.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure (`src/`, `tests/unit/`)
- [x] T002 Create requirements.txt with Streamlit and pytest dependencies in requirements.txt
- [x] T003 [P] Create empty __init__.py files in src/ and tests/unit/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create calculator.py skeleton with empty functions in src/calculator.py
- [x] T005 Create app.py skeleton with basic Streamlit title in src/app.py
- [x] T006 Create test_calculator.py skeleton with imports in tests/unit/test_calculator.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Enable basic addition, subtraction, multiplication, and division via UI

**Independent Test**: Launch app, calculate "5 + 3", verify "8" appears.

### Tests for User Story 1

- [x] T007 [P] [US1] Add unit tests for add() and subtract() in tests/unit/test_calculator.py
- [x] T008 [P] [US1] Add unit tests for multiply() and divide() (valid case) in tests/unit/test_calculator.py

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add() and subtract() functions in src/calculator.py
- [x] T010 [P] [US1] Implement multiply() and divide() functions in src/calculator.py
- [x] T011 [US1] Add numeric inputs (operand A, operand B) to UI in src/app.py
- [x] T012 [US1] Add operation selector (Add, Sub, Mul, Div) to UI in src/app.py
- [x] T013 [US1] Implement "Calculate" button and integrate with logic in src/app.py
- [x] T014 [US1] Display calculation result in UI in src/app.py

**Checkpoint**: At this point, the calculator should perform basic math correctly.

---

## Phase 4: User Story 2 - Handle Mathematical Errors (Priority: P2)

**Goal**: Gracefully handle division by zero

**Independent Test**: Input "10 / 0", verify error message appears (no crash).

### Tests for User Story 2

- [x] T015 [P] [US2] Add unit test for divide by zero raises ValueError in tests/unit/test_calculator.py

### Implementation for User Story 2

- [x] T016 [US2] Update divide() to raise ValueError on zero divisor in src/calculator.py
- [x] T017 [US2] Add error handling (try/except) in UI logic in src/app.py

**Checkpoint**: Division by zero should now show a friendly error message.

---

## Phase 5: User Story 3 - Input Validation (Priority: P3)

**Goal**: Restrict inputs to numbers

**Independent Test**: Attempt to type letters; verify UI prevents it or shows error.

### Tests for User Story 3

- [x] T018 [P] [US3] (Manual) Verify Streamlit number_input rejects text input

### Implementation for User Story 3

- [x] T019 [US3] Ensure st.number_input is configured correctly (defaults/step) in src/app.py

**Checkpoint**: UI should be robust against non-numeric input.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T020 [P] Add visual polish (header, instructions) to src/app.py
- [x] T021 Run full test suite and ensure 100% pass
- [x] T022 Update README.md with run instructions from quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies
- **Foundational (Phase 2)**: Depends on Phase 1
- **User Story 1 (Phase 3)**: Depends on Phase 2
- **User Story 2 (Phase 4)**: Depends on Phase 3 (logic builds on US1)
- **User Story 3 (Phase 5)**: Depends on Phase 3 (UI builds on US1)
- **Polish (Phase 6)**: Depends on all stories

### Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Setup & Foundational.
2. Implement US1 (Math logic + Basic UI).
3. **Validate**: Can I calculate 2+2?
4. Deploy MVP.

### Incremental Delivery

1. Add US2 (Error handling) -> Validate -> Release 1.1.
2. Add US3 (Polish inputs) -> Validate -> Release 1.2.
