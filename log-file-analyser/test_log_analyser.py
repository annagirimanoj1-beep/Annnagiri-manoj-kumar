"""Unit tests for the sample log file analyser."""

import unittest

from log_analyser import analyse, parse_line

SAMPLE_LINES = [
    "2026-01-01 09:15:02 192.0.2.10 GET /home 200",
    "2026-01-01 09:16:01 192.0.2.10 GET /home 200",
    "2026-01-01 09:17:10 192.0.2.13 GET /missing 404",
    "2026-01-01 09:18:30 192.0.2.14 POST /login 500",
    "not a valid log line",
    "",
]


class TestParseLine(unittest.TestCase):
    def test_parses_valid_line(self):
        entry = parse_line(SAMPLE_LINES[0])
        self.assertEqual(entry["method"], "GET")
        self.assertEqual(entry["path"], "/home")
        self.assertEqual(entry["status"], 200)

    def test_rejects_malformed_line(self):
        self.assertIsNone(parse_line("hello world"))

    def test_rejects_non_numeric_status(self):
        self.assertIsNone(parse_line("2026-01-01 09:15:02 192.0.2.10 GET /home OK"))


class TestAnalyse(unittest.TestCase):
    def setUp(self):
        self.summary = analyse(SAMPLE_LINES)

    def test_counts_requests_and_unparsed(self):
        self.assertEqual(self.summary["total_requests"], 4)
        self.assertEqual(self.summary["unparsed_lines"], 1)

    def test_status_counts(self):
        self.assertEqual(self.summary["status_counts"], {200: 2, 404: 1, 500: 1})

    def test_error_rate(self):
        self.assertEqual(self.summary["error_count"], 2)
        self.assertEqual(self.summary["error_rate_percent"], 50.0)

    def test_top_path(self):
        self.assertEqual(self.summary["top_paths"][0], ("/home", 2))

    def test_empty_input(self):
        summary = analyse([])
        self.assertEqual(summary["total_requests"], 0)
        self.assertEqual(summary["error_rate_percent"], 0.0)


if __name__ == "__main__":
    unittest.main()
