def add(a: float, b: float) -> float:
    """Calculates the sum of two numbers."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Calculates the difference between two numbers."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Calculates the product of two numbers."""
    return a * b

def divide(a: float, b: float) -> float:
    """Calculates the quotient of two numbers."""
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b