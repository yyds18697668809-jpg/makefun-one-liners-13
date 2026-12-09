#!/usr/bin/env python3
"""One-line entry: writes the entry text to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = "Sorry I'm late — I replied 'noted, thanks' to all 63 unread emails, including the one from Priya in Legal marked 'do not reply,' and she forwarded my reply to the whole team."

assert "\n" not in ENTRY
assert ENTRY.count("\n") == 0  # single line, no newline
assert len(ENTRY) > 0

OUTPUT_PATH = Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
os.chmod(OUTPUT_PATH, 0o644)
print(ENTRY)
