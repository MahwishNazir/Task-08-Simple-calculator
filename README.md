# Simple Calculator

A simple web-based calculator built with Python and Streamlit.

## Prerequisites

- Python 3.10+
- pip

## Installation

1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   # Activate:
   # Windows: venv\Scripts\activate
   # Linux/Mac: source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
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
