from pathlib import Path

import pytest

from src import spreadsheet


def test_load_records_from_csv_returns_data():
    records = spreadsheet.load_records_from_csv(Path("data/sample_employees.csv"))
    assert len(records) == 3
    assert records[0].employee_id == "A001"
    assert records[0].name == "田中 太郎"
