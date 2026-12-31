# Password Strength Checker (Sample Project)

A small sample / learning project in Python that scores how strong a password is based on simple rules - length, mixed case, digits, symbols, and a short list of very common passwords to avoid - and gives plain-English feedback.

This is a portfolio sample for practising input validation and security basics. It runs locally, stores nothing, and sends nothing over the network. Never type a real password you use elsewhere into sample code like this; try it only with made-up examples such as the ones in `sample_passwords.txt`.

## Files

| File | Purpose |
| --- | --- |
| `password_checker.py` | Scoring logic and command-line interface (standard library only) |
| `sample_passwords.txt` | Made-up example passwords for practice |
| `test_password_checker.py` | Unit tests using `unittest` |

## How to run

```bash
cd password-strength-checker

# Check the made-up examples in the sample file
python password_checker.py --file sample_passwords.txt

# Or be prompted to type a made-up example (input is hidden)
python password_checker.py
```

## How to test

```bash
cd password-strength-checker
python -m unittest test_password_checker.py -v
```

## Skills practised

- String checks and scoring rules
- Giving helpful validation feedback
- Hidden input with `getpass`
- Unit testing with `unittest`

## Limitations

- The score is a simple rule-based estimate, not a real security audit.
- The common-password list is tiny; real systems check against large breached-password databases.
- Length and uniqueness matter more than complexity rules - use a password manager and multi-factor authentication for real accounts.
