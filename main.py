#!/usr/bin/env python3
"""One-line entry: writes the entry text to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = 'I left ten minutes early, entered the wrong building, and nodded at strangers for ten minutes before admitting I had the wrong address.'

assert len(ENTRY) <= 140
assert "\n" not in ENTRY
assert ". " not in ENTRY  # single sentence
assert len(ENTRY) > 0

OUTPUT_PATH = Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
os.chmod(OUTPUT_PATH, 0o644)
print(ENTRY)
