from expenses import calculate_total_expenses, filter_expenses_by_category


def test_calculate_total_expenses() -> None:
    sample = [
        {"description": "coffee", "amount": 3.5, "category": "food", "date": "2026-12-08"},
        {"description": "book", "amount": 16.5, "category": "study", "date": "2026-12-08"},
    ]
    assert calculate_total_expenses(sample) == 20.0


def test_calculate_total_expenses_empty_list() -> None:
    assert calculate_total_expenses([]) == 0


def test_filter_expenses_by_category_exact_match() -> None:
    sample = [
        {"description": "laptop", "amount": 250.0, "category": "tech", "date": "2026-12-08"},
        {"description": "pizza", "amount": 12.0, "category": "food", "date": "2026-12-08"},
        {"description": "mouse", "amount": 15.0, "category": "tech", "date": "2026-12-08"},
    ]
    result = filter_expenses_by_category(sample, "tech")
    assert len(result) == 2
    assert [e["description"] for e in result] == ["laptop", "mouse"]


def test_filter_expenses_by_category_case_insensitive() -> None:
    sample = [
        {"description": "laptop", "amount": 250.0, "category": "Tech", "date": "2026-12-08"},
        {"description": "pizza", "amount": 12.0, "category": "Food", "date": "2026-12-08"},
    ]
    result = filter_expenses_by_category(sample, "TECH")
    assert len(result) == 1
    assert result[0]["description"] == "laptop"


def test_filter_expenses_by_category_no_matches() -> None:
    sample = [
        {"description": "laptop", "amount": 250.0, "category": "tech", "date": "2026-12-08"},
    ]
    assert filter_expenses_by_category(sample, "travel") == []


def test_filter_expenses_by_category_empty_list() -> None:
    assert filter_expenses_by_category([], "tech") == []
