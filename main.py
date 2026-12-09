import os
from pathlib import Path

ENTRY = 'ETH grinds higher toward $1,500 tomorrow as BTC holds $47,709 and buyers defend the Dec 5 $1,312 close after the Dec 4 $1,243 wick. Invalid below $1,312.'

assert len(ENTRY) <= 240, "entry must be at most 240 characters"

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
