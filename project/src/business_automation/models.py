from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum

class WorkStatus(StrEnum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"

@dataclass(frozen=True, slots=True)
class WorkItem:
    reference: str
    department: str
    description: str
    amount: Decimal

@dataclass(frozen=True, slots=True)
class ValidationIssue:
    row_number: int
    field: str
    message: str

@dataclass(frozen=True, slots=True)
class ProcessResult:
    accepted: tuple[WorkItem, ...]
    rejected: tuple[ValidationIssue, ...]

    @property
    def total_amount(self) -> Decimal:
        return sum((item.amount for item in self.accepted), start=Decimal("0"))
