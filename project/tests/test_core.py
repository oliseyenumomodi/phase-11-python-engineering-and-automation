from __future__ import annotations

import csv
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from business_automation.idempotency import IdempotencyStore
from business_automation.paths import safe_child
from business_automation.processing import process_csv, summarise_by_department

class AutomationTests(unittest.TestCase):
    def write_input(self, directory: Path, rows: list[list[str]]) -> Path:
        path = directory / "input.csv"
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["reference", "department", "description", "amount"])
            writer.writerows(rows)
        return path

    def test_processes_valid_and_invalid_rows(self):
        with tempfile.TemporaryDirectory() as value:
            directory = Path(value)
            path = self.write_input(directory, [
                ["REQ-001", "Operations", "Prepare report", "100.00"],
                ["A", "", "", "-1"],
            ])
            result = process_csv(path)
            self.assertEqual(len(result.accepted), 1)
            self.assertGreaterEqual(len(result.rejected), 1)
            self.assertEqual(result.total_amount, Decimal("100.00"))

    def test_rejects_duplicate_reference(self):
        with tempfile.TemporaryDirectory() as value:
            directory = Path(value)
            path = self.write_input(directory, [
                ["REQ-001", "Operations", "Prepare report", "100.00"],
                ["REQ-001", "Sales", "Second record", "50.00"],
            ])
            result = process_csv(path)
            self.assertEqual(len(result.accepted), 1)
            self.assertTrue(any(issue.message == "Duplicate reference." for issue in result.rejected))

    def test_summarises_by_department(self):
        with tempfile.TemporaryDirectory() as value:
            directory = Path(value)
            path = self.write_input(directory, [
                ["REQ-001", "Operations", "Prepare report", "100.00"],
                ["REQ-002", "Operations", "Archive input", "25.00"],
            ])
            result = process_csv(path)
            self.assertEqual(summarise_by_department(result.accepted), {"Operations": "125.00"})

    def test_safe_child_rejects_escape(self):
        with tempfile.TemporaryDirectory() as value:
            base = Path(value) / "output"
            base.mkdir()
            with self.assertRaises(ValueError):
                safe_child(base, "../outside.txt")

    def test_idempotency_returns_original_result(self):
        store = IdempotencyStore()
        first = store.save("key-0001", "fingerprint", {"accepted": 2})
        second = store.resolve("key-0001", "fingerprint")
        self.assertEqual(first, second)
        with self.assertRaises(ValueError):
            store.resolve("key-0001", "different")

if __name__ == "__main__":
    unittest.main()
