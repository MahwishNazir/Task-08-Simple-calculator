# Research: Simple Calculator (Streamlit)

**Feature Branch**: `001-simple-calculator`
**Date**: 2025-12-01

## Technology Selection

### User Interface: Streamlit
**Decision**: Use Streamlit for the web interface.
**Rationale**:
- Requested explicitly by the user.
- Extremely low boilerplate for data/math apps.
- Built-in widgets for numeric input and error display.
- "Simplicity" constitution principle alignment (no complex frontend build chain like React).

### Language: Python
**Decision**: Python 3.x.
**Rationale**:
- Native language of Streamlit.
- Excellent support for mathematical operations.
- Robust testing ecosystem (pytest).

### Testing Framework: pytest
**Decision**: Use `pytest` for unit testing.
**Rationale**:
- Standard in Python ecosystem.
- Simple fixture system.
- Easy to integrate with CI/CD.

## Architecture Pattern

**Decision**: Separation of Concerns (Logic vs. UI).
**Rationale**:
- To satisfy the "Testability" constitution principle, we cannot put calculation logic directly inside the Streamlit render function (which is hard to unit test).
- **Approach**:
    - `src/calculator.py`: Pure Python functions for math (add, sub, mul, div). No Streamlit dependencies.
    - `src/app.py`: Streamlit UI code that imports `src/calculator.py`.
    - `tests/test_calculator.py`: Unit tests targeting `src/calculator.py`.

## Alternatives Considered

- **Flask/Django + HTML**: Rejected as too complex for a simple calculator (violates Simplicity).
- **CLI**: Rejected per user request.
- **Jupyter Notebook**: Good for math, but not a standalone app experience.
