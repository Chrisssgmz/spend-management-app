from pathlib import Path

from storage import load_expenses, save_expenses


def test_save_and_load_expenses(tmp_path: Path) -> None:
    sample = [
        {"description": "café", "amount": 4.5, "category": "comida", "date": "2026-12-08"},
        {"description": "mouse", "amount": 15.0, "category": "tech", "date": "2026-12-08"},
    ]
    file_path = tmp_path / "expenses.json"

    save_expenses(sample, file_path)
    loaded = load_expenses(file_path)

    assert loaded == sample


def test_load_expenses_missing_file_returns_empty_list(tmp_path: Path) -> None:
    missing_file = tmp_path / "does_not_exist.json"
    assert load_expenses(missing_file) == []


def test_load_expenses_corrupted_json_returns_empty_list(tmp_path: Path) -> None:
    corrupted_file = tmp_path / "corrupted.json"
    corrupted_file.write_text("{not valid json", encoding="utf-8")

    assert load_expenses(corrupted_file) == []


def test_save_expenses_preserves_utf8_characters(tmp_path: Path) -> None:
    sample = [
        {"description": "niño café", "amount": 10.0, "category": "acción", "date": "2026-12-08"},
    ]
    file_path = tmp_path / "utf8.json"

    save_expenses(sample, file_path)
    raw_content = file_path.read_text(encoding="utf-8")

    assert "niño café" in raw_content
    assert "acción" in raw_content
