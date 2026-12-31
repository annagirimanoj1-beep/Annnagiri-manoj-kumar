# Log File Analyser (Sample Project)

A small sample / learning project in Python that reads a web-server style log file and summarises it: total requests, counts by HTTP status code, the most requested paths, and the error rate.

This is a portfolio sample, not a production monitoring tool. The included `sample.log` contains fictional entries written for practice - it is not data from a real server.

## Files

| File | Purpose |
| --- | --- |
| `log_analyser.py` | Parser and summary code (Python standard library only) |
| `sample.log` | Fictional sample log lines |
| `test_log_analyser.py` | Unit tests using `unittest` |

## Log format expected

```text
2026-01-01 09:15:02 192.0.2.10 GET /home 200
```

That is: date, time, IP address, HTTP method, path and status code, separated by spaces. Lines that do not match are counted as unparsed instead of crashing the script.

## How to run

```bash
cd log-file-analyser
python log_analyser.py sample.log
```

## How to test

```bash
cd log-file-analyser
python -m unittest test_log_analyser.py -v
```

## Skills practised

- Parsing text files and handling malformed lines
- Counting and grouping with `collections.Counter`
- Command-line arguments with `argparse`
- Unit testing with `unittest`

## Limitations

- Supports only the simple space-separated format above, not full Apache/Nginx combined log format.
- Reads the whole file into memory; very large logs would need streaming.
- No alerting, dashboards or real-time tailing.
