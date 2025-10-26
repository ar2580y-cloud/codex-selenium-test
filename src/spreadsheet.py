"""Spreadsheet integration helpers."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

import csv


@dataclass
class EmployeeRecord:
    employee_id: str
    name: str
    retirement_date: str
    loss_reason: str


def load_records_from_csv(path: Path) -> List[EmployeeRecord]:
    """Load employee records from a CSV file."""
    records: List[EmployeeRecord] = []
    with path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            records.append(
                EmployeeRecord(
                    employee_id=row["employee_id"],
                    name=row["name"],
                    retirement_date=row["retirement_date"],
                    loss_reason=row["loss_reason"],
                )
            )
    return records


def merge_records(primary: Iterable[EmployeeRecord], secondary: Iterable[EmployeeRecord]) -> List[EmployeeRecord]:
    """Simple merge helper keeping the first occurrence of employee_id."""
    seen = set()
    merged: List[EmployeeRecord] = []
    for record in list(primary) + list(secondary):
        if record.employee_id in seen:
            continue
        seen.add(record.employee_id)
        merged.append(record)
    return merged
