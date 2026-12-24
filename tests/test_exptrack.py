from exptrack import clean_expenses, filterbymonth, summarizebycate


def test_clean_expenses_valid_and_skips_bad_rows():
    rows = [
        {"date": "2026-12-01", "category": "food", "amount": "200", "description": "shawarma"},
        {"date": "2026-12-02", "category": "food", "amount": "abc", "description": "bad text"},
        {"date": "2026-12-03", "category": "travel", "amount": "", "description": "missing"},
        {"date": "2026-12-04", "category": "food", "amount": "-50", "description": "negative"},
    ]

    cleaned = clean_expenses(rows)

    assert len(cleaned) == 1
    assert cleaned[0]["amount"] == 200.0
    assert isinstance(cleaned[0]["amount"], float)


def test_summarizebycate_totals_and_empty():
    rows = [
        {"date": "2026-12-01", "category": "food", "amount": 200.0},
        {"date": "2026-12-03", "category": "food", "amount": 30.0},
        {"date": "2026-11-01", "category": "travel", "amount": 50.0},
    ]

    assert summarizebycate(rows) == {"food": 230.0, "travel": 50.0}
    assert summarizebycate([]) == {}


def test_filterbymonth_matches_and_none():
    rows = [
        {"date": "2026-12-01", "category": "food", "amount": 200.0},
        {"date": "2026-11-01", "category": "travel", "amount": 50.0},
        {"date": "2026-12-15", "category": "food", "amount": 80.0},
    ]

    dec_rows = filterbymonth(rows, "2026-12")
    assert len(dec_rows) == 2
    assert all(r["date"].startswith("2026-12") for r in dec_rows)

    assert filterbymonth(rows, None) == rows