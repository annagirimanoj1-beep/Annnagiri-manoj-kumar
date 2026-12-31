"""Sample log file analyser.

Learning project: parse simple space-separated web-server style log lines
and summarise requests, status codes, paths and error rate.
Uses only the Python standard library.
"""

import argparse
import sys
from collections import Counter


def parse_line(line):
    """Parse one log line, or return None if it does not match the format.

    Expected: DATE TIME IP METHOD PATH STATUS
    Example:  2026-01-01 09:15:02 192.0.2.10 GET /home 200
    """
    parts = line.strip().split()
    if len(parts) != 6:
        return None
    date, time, ip_address, method, path, status = parts
    if not status.isdigit():
        return None
    return {
        "date": date,
        "time": time,
        "ip": ip_address,
        "method": method.upper(),
        "path": path,
        "status": int(status),
    }


def analyse(lines):
    """Summarise an iterable of log lines."""
    entries = []
    unparsed = 0
    for line in lines:
        if not line.strip():
            continue
        entry = parse_line(line)
        if entry is None:
            unparsed += 1
        else:
            entries.append(entry)
    total = len(entries)
    errors = sum(1 for entry in entries if entry["status"] >= 400)
    return {
        "total_requests": total,
        "unparsed_lines": unparsed,
        "status_counts": dict(Counter(entry["status"] for entry in entries)),
        "method_counts": dict(Counter(entry["method"] for entry in entries)),
        "top_paths": Counter(entry["path"] for entry in entries).most_common(5),
        "error_count": errors,
        "error_rate_percent": round(errors / total * 100, 2) if total else 0.0,
    }


def format_summary(summary):
    lines = [
        f"Total requests: {summary['total_requests']}",
        f"Unparsed lines: {summary['unparsed_lines']}",
        f"Errors (4xx/5xx): {summary['error_count']} "
        f"({summary['error_rate_percent']:.2f}%)",
        "By status code:",
    ]
    for status in sorted(summary["status_counts"]):
        lines.append(f"  {status}: {summary['status_counts'][status]}")
    lines.append("Top paths:")
    for path, count in summary["top_paths"]:
        lines.append(f"  {path}: {count}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sample log file analyser")
    parser.add_argument("logfile", help="Path to the log file, for example sample.log")
    args = parser.parse_args(argv)
    try:
        with open(args.logfile, encoding="utf-8") as handle:
            summary = analyse(handle)
    except OSError as error:
        print(f"Could not read log file: {error}", file=sys.stderr)
        return 1
    print(format_summary(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
