"""Validate local JSONL chat fixtures before replay."""
import argparse
import json
from pathlib import Path

ROLES = {"system", "user", "assistant"}


def check(lines):
    errors = []
    previous = None
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except (ValueError, RecursionError):
            errors.append((number, "invalid JSON"))
            continue
        role = event.get("role") if isinstance(event, dict) else None
        if not isinstance(role, str) or role not in ROLES:
            errors.append((number, "expected a system, user, or assistant role"))
            continue
        content = event.get("content")
        if not isinstance(content, str) or not content.strip():
            errors.append((number, "expected nonempty text content"))
        if role == "system" and previous is not None:
            errors.append((number, "system message must appear first"))
        if role == "assistant" and previous != "user":
            errors.append((number, "assistant message must follow a user message"))
        previous = role
    if previous is None and not errors:
        errors.append((0, "fixture has no messages"))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig") as stream:
            errors = check(stream)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    for line, message in errors:
        print(f"line {line}: {message}" if line else message)
    if not errors:
        print("Fixture passed validation.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
