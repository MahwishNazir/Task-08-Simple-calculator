# Internal API Contract: Calculator Module

**Module**: `src.calculator`

This module provides pure functions for mathematical operations. It MUST NOT depend on Streamlit.

## Functions

### `add`
Calculates the sum of two numbers.
- **Input**: `a` (float), `b` (float)
- **Output**: `float`
- **Exceptions**: `OverflowError` (if result too large)

### `subtract`
Calculates the difference between two numbers.
- **Input**: `a` (float), `b` (float)
- **Output**: `float`

### `multiply`
Calculates the product of two numbers.
- **Input**: `a` (float), `b` (float)
- **Output**: `float`
- **Exceptions**: `OverflowError`

### `divide`
Calculates the quotient of two numbers.
- **Input**: `a` (float), `b` (float)
- **Output**: `float`
- **Exceptions**: 
  - `ValueError`: If `b` is 0 (Message: "Division by zero is not allowed")
  - `OverflowError`

## Interface Definition (Python Type Hints)

```python
def add(a: float, b: float) -> float: ...
def subtract(a: float, b: float) -> float: ...
def multiply(a: float, b: float) -> float: ...
def divide(a: float, b: float) -> float: ...
```
