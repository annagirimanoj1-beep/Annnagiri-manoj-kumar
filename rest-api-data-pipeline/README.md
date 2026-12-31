# REST API Data Pipeline (Sample Project)

A small sample / learning project that shows a simple extract, transform and load (ETL) flow in Python: read JSON records from a REST API (or from the included fictional sample file), clean and validate them, summarise them, and write the result to CSV.

This is a portfolio sample, not a production system. The records in `sample_data.json` are fictional and are included only so the project can be run and tested offline.

## What it does

1. **Extract** - fetches JSON from a URL with the standard-library `urllib`, or loads `sample_data.json` when no URL is given.
2. **Transform** - trims text, normalises status values, converts amounts to numbers, and skips records that are missing required fields.
3. **Load** - writes cleaned records to a CSV file and prints a short summary (record count and total amount by status).

## Files

| File | Purpose |
| --- | --- |
| `pipeline.py` | The pipeline code (Python standard library only) |
| `sample_data.json` | Fictional sample records in the shape of an API response |
| `test_pipeline.py` | Unit tests using `unittest` |

## How to run

```bash
cd rest-api-data-pipeline

# Offline run using the fictional sample data
python pipeline.py --input sample_data.json --output output.csv

# Run against a JSON REST endpoint that returns a list of records
# (or an object with a "records" list)
python pipeline.py --url https://example.com/api/orders --output output.csv
```

Each record is expected to have `id`, `customer`, `amount` and `status` fields.

## How to test

```bash
cd rest-api-data-pipeline
python -m unittest test_pipeline.py -v
```

## Skills practised

- Calling a REST API and handling JSON responses
- Data cleaning and basic validation
- Writing CSV output
- Command-line arguments with `argparse`
- Unit testing with `unittest`

## Limitations

- No authentication, pagination or retry logic - a real pipeline would need those.
- Invalid records are skipped and counted, not sent to a dead-letter store.
- Amounts are handled as plain numbers; no currency conversion is performed.
