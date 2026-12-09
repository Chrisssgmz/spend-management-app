# Personal Expense Manager

A simple command-line application written in Python to track personal expenses and store them locally in a JSON file.

## Features

- Register expenses with description, amount, category, and automatic date.
- View all registered expenses in a formatted table with the total amount.
- Filter expenses by category (case-insensitive).
- Delete expenses by index.
- Automatic persistence in `expenses.json`.

## Project Structure

- `main.py` - CLI interface, input validation, and main menu loop.
- `expenses.py` - Core logic for filtering and calculating totals.
- `storage.py` - JSON file loading and saving.
- `tests/` - Unit tests using `pytest`.

## Requirements

- Python 3.10 or higher.

## Usage

Run the application from the project root:

```bash
python3 main.py
```

Follow the interactive menu options (1-5) to manage your expenses. Press `Ctrl+C` or select option `5` to exit.

## Running Tests

Create a virtual environment, install `pytest`, and run the test suite:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
python -m pytest -v
```
