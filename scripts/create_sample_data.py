"""Generate sample CSV data for development and tests."""
from __future__ import annotations

import csv
from pathlib import Path

SAMPLE_DATA = [
    {"employee_id": "A001", "name": "田中 太郎", "retirement_date": "2024-10-31", "loss_reason": "retirement"},
    {"employee_id": "A002", "name": "山田 花子", "retirement_date": "2024-11-15", "loss_reason": "resignation"},
    {"employee_id": "A003", "name": "佐藤 次郎", "retirement_date": "2024-12-01", "loss_reason": "contract_end"},
]


def main() -> None:
    output_path = Path("data/sample_employees.csv")
    output_path.parent.mkdir(exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["employee_id", "name", "retirement_date", "loss_reason"])
        writer.writeheader()
        writer.writerows(SAMPLE_DATA)

    print(f"Sample data written to {output_path}")


if __name__ == "__main__":
    main()
