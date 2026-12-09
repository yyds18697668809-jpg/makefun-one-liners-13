#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = 'Miso killed my basil plant four times; I replant it every Sunday, and he now treats my forgiveness as part of the watering schedule.'

assert len(ENTRY) <= 200, len(ENTRY)

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
