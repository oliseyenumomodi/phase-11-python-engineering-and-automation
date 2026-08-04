from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum

class WorkStatus(StrEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    REJECTED = "rejected"

@dataclass(frozen=True, slots=True)
class WorkItem:
    reference: str
    category: str
    amount: Decimal
    status: WorkStatus = WorkStatus.PENDING
