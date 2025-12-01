# Quickstart: Simple Calculator

## Prerequisites

- Python 3.10+
- pip

## Installation

1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```
3. Install dependencies:
   ```bash
   pip install streamlit pytest
   ```

## Running the App

To start the calculator UI:

```bash
streamlit run src/app.py
```

The app will open in your default browser at `http://localhost:8501`.

## Running Tests

To verify correctness:

```bash
pytest tests/
```
