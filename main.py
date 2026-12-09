import os
from pathlib import Path

ENTRY = '$57.50: SOL dips to retest the Dec 5 $57.6 close after its Dec 4 $52 flush, then buyers step in.'

assert "\n" not in ENTRY, "entry must be a single line"

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
