from __future__ import annotations

import csv
import hashlib
from collections.abc import Iterable
from pathlib import Path
from .models import ProcessResult, ValidationIssue, WorkItem
from .validation import parse_row, validate_headers

def input_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def process_csv(path: Path) -> ProcessResult:
    accepted: list[WorkItem] = []
    rejected: list[ValidationIssue] = []
    seen: set[str] = set()

    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        validate_headers(reader.fieldnames)

        for row_number, row in enumerate(reader, start=2):
            item, issues = parse_row(row_number, row)
            if item and item.reference in seen:
                issues.append(ValidationIssue(row_number, "reference", "Duplicate reference."))
                item = None
            if item:
                seen.add(item.reference)
                accepted.append(item)
            rejected.extend(issues)

    return ProcessResult(tuple(accepted), tuple(rejected))

def summarise_by_department(items: Iterable[WorkItem]) -> dict[str, str]:
    totals: dict[str, object] = {}
    for item in items:
        totals[item.department] = totals.get(item.department, 0) + item.amount
    return {key: str(value) for key, value in sorted(totals.items())}
