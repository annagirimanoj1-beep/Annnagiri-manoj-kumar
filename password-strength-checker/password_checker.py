"""Sample password strength checker.

Learning project: score a made-up password with simple rules and give
feedback. Runs locally only - nothing is stored or sent anywhere.
Do not enter a real password that you use elsewhere.
"""

import argparse
import getpass
import string
import sys

COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "letmein",
    "admin", "welcome", "password123", "iloveyou", "abc123",
}


def check_password(password):
    """Return {score (0-5), rating, feedback list} for a password."""
    feedback = []
    score = 0
    if password.lower() in COMMON_PASSWORDS:
        return {"score": 0, "rating": "Very weak",
                "feedback": ["This is a very common password - never use it."]}
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12 or more is better).")
    if len(password) >= 12:
        score += 1
    if any(char.islower() for char in password) and any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Mix upper-case and lower-case letters.")
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one digit.")
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add at least one symbol, for example ! or #.")
    ratings = {0: "Very weak", 1: "Weak", 2: "Weak", 3: "Fair",
               4: "Strong", 5: "Very strong"}
    return {"score": score, "rating": ratings[score], "feedback": feedback}


def format_result(password):
    result = check_password(password)
    lines = [f"Score: {result['score']}/5 - {result['rating']}"]
    lines.extend(f"  - {item}" for item in result["feedback"])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sample password strength checker")
    parser.add_argument("--file", help="File with one made-up example per line")
    args = parser.parse_args(argv)
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as handle:
                examples = [line.strip() for line in handle if line.strip()]
        except OSError as error:
            print(f"Could not read file: {error}", file=sys.stderr)
            return 1
        for example in examples:
            print(f"Example: {example}")
            print(format_result(example))
    else:
        password = getpass.getpass("Type a made-up example password: ")
        print(format_result(password))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
