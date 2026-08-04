from __future__ import annotations

import csv
import json
from pathlib import Path
from .models import ProcessResult
from .paths import safe_child
from .processing import summarise_by_department

def write_json_summary(result: ProcessResult, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = safe_child(output_dir, "summary.json")
    path.write_text(
        json.dumps(
            {
                "accepted": len(result.accepted),
                "rejected": len(result.rejected),
                "totalAmount": str(result.total_amount),
                "departments": summarise_by_department(result.accepted),
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    return path

def write_rejected_csv(result: ProcessResult, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = safe_child(output_dir, "rejected.csv")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["row_number", "field", "message"])
        for issue in result.rejected:
            writer.writerow([issue.row_number, issue.field, issue.message])
    return path

def write_workbook(result: ProcessResult, output_dir: Path) -> Path:
    from openpyxl import Workbook

    output_dir.mkdir(parents=True, exist_ok=True)
    path = safe_child(output_dir, "automation-report.xlsx")
    workbook = Workbook()
    summary = workbook.active
    summary.title = "Summary"
    summary.append(["Metric", "Value"])
    summary.append(["Accepted", len(result.accepted)])
    summary.append(["Rejected", len(result.rejected)])
    summary.append(["Total Amount", str(result.total_amount)])

    accepted = workbook.create_sheet("Accepted")
    accepted.append(["Reference", "Department", "Description", "Amount"])
    for item in result.accepted:
        accepted.append([item.reference, item.department, item.description, str(item.amount)])

    rejected = workbook.create_sheet("Rejected")
    rejected.append(["Row", "Field", "Message"])
    for issue in result.rejected:
        rejected.append([issue.row_number, issue.field, issue.message])

    workbook.save(path)
    return path
