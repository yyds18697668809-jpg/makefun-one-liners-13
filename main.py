#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = 'hotfix: Friday 5:02pm, the promo code stacked with itself and sold $40 hoodies for $4; capped it at one use, refunded 61 orders, and the only approver left is Monday'

assert ENTRY.count(chr(10)) == 0, 'entry must be exactly one line'

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
