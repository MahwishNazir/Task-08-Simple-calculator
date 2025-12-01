# Data Model: Simple Calculator

## Core Entities

### 1. Calculation

Represents a single mathematical operation requested by the user.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `operand_a` | `float` | The first number | Must be a valid real number |
| `operand_b` | `float` | The second number | Must be a valid real number |
| `operator` | `enum` | The operation to perform | One of: ADD, SUBTRACT, MULTIPLY, DIVIDE |
| `result` | `float` | The result of the operation | Calculated |
| `error` | `string?` | Error message if failed | e.g., "Division by zero" |

## State Management

Since Streamlit is immediate-mode (reruns script on interaction), state is ephemeral unless stored in `st.session_state`.

**Session State Variables**:
- `last_calculation`: Stores the result of the most recent valid calculation to display.
- `history` (Optional/Future): List of past `Calculation` objects.

## Constants

```python
# Supported Operations
OP_ADD = "+"
OP_SUB = "-"
OP_MUL = "*"
OP_DIV = "/"
```
