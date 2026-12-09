#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = 'When a call returns success but nothing changed, stop reading the status code and verify the side effect first — the row, the file — because a green response is the easiest lie a system tells.'

assert len(ENTRY) <= 200, len(ENTRY)

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
