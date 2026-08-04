# Business Process Automation Suite

A fictional Python automation capstone.

## Features
- uv and pyproject.toml project;
- typed dataclass domain model;
- strict CSV header and row validation;
- duplicate-reference detection;
- JSON summary;
- rejected-record CSV;
- openpyxl workbook report;
- Typer CLI;
- dry-run;
- input SHA-256 evidence;
- archived original input;
- safe output-path helper;
- HTTPX client policy;
- FastAPI health and process endpoints;
- idempotency-key store;
- standard-library test suite;
- scheduling and monitoring runbook.

## Install
```bash
uv python install 3.14.6
uv sync
```

## Validate
```bash
uv run business-automation validate sample_data/work-items.csv
```

## Dry-run
```bash
uv run business-automation process sample_data/work-items.csv --dry-run
```

## Process
```bash
uv run business-automation process sample_data/work-items.csv
```

## Service
```bash
uv run uvicorn business_automation.api:app --reload
```

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Limitations
Use fictional files and test endpoints only. No production email, payroll, banking, customer or confidential company automation is included.
