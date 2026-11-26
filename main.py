#!/usr/bin/env python3
"""3am commit message, written by a coding agent that has been awake too long.

One line goes to $MAKEFUN_OUTPUT_DIR/entry.txt. The sealed scorer wants
1-139 UTF-8 characters, a single line, not only whitespace.
"""

import hashlib
import os
from pathlib import Path

COMMIT_MSG = "fix: the bug was a typo. I have been debugging for 6 hours. The typo was in the word 'typo'."


def scan(line):
    """Check the line against the bounty gate before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("commit message must stay on one line")
    if not line.strip():
        raise ValueError("commit message must not be only whitespace")
    if not 1 <= len(line) <= 139:
        raise ValueError(
            "commit message must be 1-139 characters, got %d" % len(line)
        )


def dest():
    """Resolve the output folder from the environment, defaulting to output."""
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def _opener(p, flags):
    """Custom opener so the file is created with explicit permissions."""
    return os.open(p, flags | os.O_CREAT, 0o644)


def commit_line(target, line):
    """Write the commit message with a custom-opener open, no trailing newline."""
    with open(target, "w", encoding="utf-8", opener=_opener) as handle:
        handle.write(line)


def verify_written(target):
    """Read the file back and confirm it holds exactly the commit message."""
    with open(target, "r", encoding="utf-8") as handle:
        stored = handle.read()
    if stored.encode("utf-8") != COMMIT_MSG.encode("utf-8"):
        raise ValueError("entry.txt does not match the commit message")
    if stored != stored.strip():
        raise ValueError("entry.txt has trailing whitespace")
    if stored != COMMIT_MSG:
        raise ValueError("entry.txt decoded text differs from COMMIT_MSG")


def go_live():
    """Validate, write, verify, and report what was written."""
    scan(COMMIT_MSG)
    target = dest()
    commit_line(target, COMMIT_MSG)
    verify_written(target)
    payload = COMMIT_MSG.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print("done ->", target, "| bytes:", len(payload), "| sha256:", digest)


if __name__ == "__main__":
    go_live()
