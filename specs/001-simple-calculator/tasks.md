---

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
