import pathlib
import json
from typing import Any


FILE_NAME = pathlib.Path(__file__).parent / "expenses.json"


def load_expenses(file_name: pathlib.Path | str) -> list[dict[str, Any]]:
    """Loads the list of expenses from a JSON file."""
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print(
            f"Warning: Could not load expenses from {file_name}. Starting with an empty list."
        )
        ##
        # TODO: Implement backup and recovery mechanism for the expenses file in case of corruption or loss.
        ##
        return []


def save_expenses(
    expenses: list[dict[str, Any]], file_name: pathlib.Path | str
) -> None:
    """Saves the list of expenses to a JSON file."""
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2, ensure_ascii=False)
