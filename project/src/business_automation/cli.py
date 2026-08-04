from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path
import typer

from .processing import input_hash, process_csv
from .reports import write_json_summary, write_rejected_csv, write_workbook

app = typer.Typer(help="Fictional business-process automation suite.")

@app.command()
def validate(input_path: Path) -> None:
    result = process_csv(input_path)
    typer.echo(json.dumps({
        "accepted": len(result.accepted),
        "rejected": len(result.rejected),
        "totalAmount": str(result.total_amount),
    }))
    if result.rejected:
        raise typer.Exit(code=2)

@app.command()
def process(
    input_path: Path,
    output_dir: Path = Path("output"),
    archive_dir: Path = Path("archive"),
    dry_run: bool = False,
    workbook: bool = True,
) -> None:
    result = process_csv(input_path)
    typer.echo(f"Accepted: {len(result.accepted)}")
    typer.echo(f"Rejected: {len(result.rejected)}")
    typer.echo(f"Input SHA-256: {input_hash(input_path)}")

    if dry_run:
        typer.echo("Dry-run: no output files were written.")
        return

    summary = write_json_summary(result, output_dir)
    rejected = write_rejected_csv(result, output_dir)
    workbook_path = write_workbook(result, output_dir) if workbook else None

    archive_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    archived = archive_dir / f"{stamp}-{input_path.name}"
    shutil.copy2(input_path, archived)

    typer.echo(f"Summary: {summary}")
    typer.echo(f"Rejected: {rejected}")
    if workbook_path:
        typer.echo(f"Workbook: {workbook_path}")
    typer.echo(f"Archived input: {archived}")

if __name__ == "__main__":
    app()
