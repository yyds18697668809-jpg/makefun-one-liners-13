#!/usr/bin/env python3
"""One-line entry: writes the entry text to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = "I missed the deadline because I set three alarms, snoozed all three to fix one last typo, and the typo was in the sentence 'Submitted on time, as promised' — which I sent at 12:07 with the typo still in it."

assert "\n" not in ENTRY
assert ". " not in ENTRY  # single sentence
assert ENTRY.endswith(".")
assert len(ENTRY) > 0

OUTPUT_PATH = Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
os.chmod(OUTPUT_PATH, 0o644)
print(ENTRY)
