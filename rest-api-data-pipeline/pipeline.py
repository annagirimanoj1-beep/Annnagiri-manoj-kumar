"""Sample REST API data pipeline.

Learning project: extract JSON records from a REST API (or a local sample
file), clean and validate them, summarise them, and write them to CSV.
Uses only the Python standard library.
"""

import argparse
import csv
import json
import sys
import urllib.request
from collections import defaultdict

REQUIRED_FIELDS = ("id", "customer", "amount", "status")


def extract_records(payload):
    """Return the list of records from an API payload.

    Accepts either a bare list or an object with a "records" list.
    """
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict) and isinstance(payload.get("records"), list):
        return payload["records"]
    raise ValueError("Payload must be a list or an object with a 'records' list")


def fetch_json(url, timeout=30):
    """Fetch and decode JSON from a REST endpoint."""
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def load_json_file(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def clean_record(record):
    """Return a cleaned record, or None if it is missing/invalid data."""
    if not isinstance(record, dict):
        return None
    if any(record.get(field) in (None, "") for field in REQUIRED_FIELDS):
        return None
    try:
        amount = round(float(str(record["amount"]).replace(",", "").strip()), 2)
    except (TypeError, ValueError):
        return None
    customer = " ".join(str(record["customer"]).split())
    status = str(record["status"]).strip().lower()
    if not customer or not status:
        return None
    return {
        "id": str(record["id"]).strip(),
        "customer": customer,
        "amount": amount,
        "status": status,
    }


def transform(records):
    """Clean all records. Returns (cleaned, skipped_count)."""
    cleaned = []
    skipped = 0
    for record in records:
        result = clean_record(record)
        if result is None:
            skipped += 1
        else:
            cleaned.append(result)
    return cleaned, skipped


def summarise(records):
    """Return count and total amount grouped by status."""
    summary = defaultdict(lambda: {"count": 0, "total_amount": 0.0})
    for record in records:
        bucket = summary[record["status"]]
        bucket["count"] += 1
        bucket["total_amount"] = round(bucket["total_amount"] + record["amount"], 2)
    return dict(summary)


def write_csv(records, path):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(REQUIRED_FIELDS))
        writer.writeheader()
        writer.writerows(records)


def run(payload, output_path):
    records = extract_records(payload)
    cleaned, skipped = transform(records)
    write_csv(cleaned, output_path)
    return {"written": len(cleaned), "skipped": skipped, "summary": summarise(cleaned)}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sample REST API data pipeline")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--url", help="REST endpoint returning JSON records")
    source.add_argument("--input", help="Local JSON file (for example sample_data.json)")
    parser.add_argument("--output", default="output.csv", help="CSV file to write")
    args = parser.parse_args(argv)

    try:
        payload = fetch_json(args.url) if args.url else load_json_file(args.input)
        result = run(payload, args.output)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Pipeline failed: {error}", file=sys.stderr)
        return 1

    print(f"Wrote {result['written']} records to {args.output} "
          f"({result['skipped']} skipped as invalid)")
    for status, values in sorted(result["summary"].items()):
        print(f"  {status}: {values['count']} records, total {values['total_amount']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
