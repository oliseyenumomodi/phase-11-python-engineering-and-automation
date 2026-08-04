from __future__ import annotations

from decimal import Decimal, InvalidOperation
from .models import ValidationIssue, WorkItem

REQUIRED_HEADERS = ("reference", "department", "description", "amount")

def validate_headers(fieldnames: list[str] | None) -> None:
    if fieldnames is None:
        raise ValueError("Input file does not contain a header row.")
    normalised = tuple(name.strip() for name in fieldnames)
    if normalised != REQUIRED_HEADERS:
        raise ValueError(
            f"Expected headers {REQUIRED_HEADERS}; received {normalised}."
        )

def parse_row(row_number: int, row: dict[str, str]) -> tuple[WorkItem | None, list[ValidationIssue]]:
    issues: list[ValidationIssue] = []
    reference = row.get("reference", "").strip()
    department = row.get("department", "").strip()
    description = row.get("description", "").strip()
    amount_text = row.get("amount", "").strip()

    if len(reference) < 3:
        issues.append(ValidationIssue(row_number, "reference", "Reference is too short."))
    if len(department) < 2:
        issues.append(ValidationIssue(row_number, "department", "Department is required."))
    if len(description) < 3:
        issues.append(ValidationIssue(row_number, "description", "Description is too short."))

    try:
        amount = Decimal(amount_text)
        if amount < 0:
            raise InvalidOperation
    except (InvalidOperation, ValueError):
        amount = Decimal("0")
        issues.append(ValidationIssue(row_number, "amount", "Amount must be non-negative."))

    if issues:
        return None, issues

    return WorkItem(reference, department, description, amount), []
