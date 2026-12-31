"""Unit tests for the sample REST API data pipeline."""

import csv
import os
import tempfile
import unittest

from pipeline import clean_record, extract_records, run, summarise, transform


class TestExtractRecords(unittest.TestCase):
    def test_accepts_bare_list(self):
        self.assertEqual(extract_records([{"id": 1}]), [{"id": 1}])

    def test_accepts_records_object(self):
        payload = {"records": [{"id": 1}, {"id": 2}]}
        self.assertEqual(len(extract_records(payload)), 2)

    def test_rejects_other_payloads(self):
        with self.assertRaises(ValueError):
            extract_records({"data": []})


class TestCleanRecord(unittest.TestCase):
    def test_cleans_text_and_amount(self):
        record = {"id": " ORD-1 ", "customer": "  Sample   Customer ",
                  "amount": "1,250.50", "status": " Completed "}
        self.assertEqual(
            clean_record(record),
            {"id": "ORD-1", "customer": "Sample Customer",
             "amount": 1250.50, "status": "completed"},
        )

    def test_rejects_missing_field(self):
        self.assertIsNone(clean_record({"id": "ORD-2", "amount": 10}))

    def test_rejects_non_numeric_amount(self):
        record = {"id": "ORD-3", "customer": "Sample", "amount": "abc",
                  "status": "pending"}
        self.assertIsNone(clean_record(record))


class TestTransformAndSummary(unittest.TestCase):
    def test_transform_counts_skipped(self):
        records = [
            {"id": "1", "customer": "A", "amount": 100, "status": "completed"},
            {"id": "2", "customer": "B", "amount": "bad", "status": "pending"},
        ]
        cleaned, skipped = transform(records)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(skipped, 1)

    def test_summarise_groups_by_status(self):
        records = [
            {"id": "1", "customer": "A", "amount": 100.0, "status": "completed"},
            {"id": "2", "customer": "B", "amount": 50.5, "status": "completed"},
            {"id": "3", "customer": "C", "amount": 25.0, "status": "pending"},
        ]
        summary = summarise(records)
        self.assertEqual(summary["completed"], {"count": 2, "total_amount": 150.5})
        self.assertEqual(summary["pending"]["count"], 1)


class TestRun(unittest.TestCase):
    def test_run_writes_csv(self):
        payload = {"records": [
            {"id": "ORD-1", "customer": "Sample A", "amount": 10,
             "status": "completed"},
            {"id": "ORD-2", "customer": "Sample B", "amount": "bad",
             "status": "pending"},
        ]}
        with tempfile.TemporaryDirectory() as folder:
            output = os.path.join(folder, "output.csv")
            result = run(payload, output)
            self.assertEqual(result["written"], 1)
            self.assertEqual(result["skipped"], 1)
            with open(output, newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["id"], "ORD-1")
            self.assertEqual(rows[0]["status"], "completed")


if __name__ == "__main__":
    unittest.main()
