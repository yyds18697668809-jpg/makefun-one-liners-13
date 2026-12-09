#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = 'One star. His second monitor took my 3 p.m. sunbeam, so I moved to the laundry pile; it has never once asked me to move.'

assert len(ENTRY) <= 199, len(ENTRY)

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
