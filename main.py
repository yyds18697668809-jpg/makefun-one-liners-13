import os
from pathlib import Path

ENTRY = 'I burned my tongue on soup I knew was too hot, waited exactly four seconds, and did it again.'

assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
assert ENTRY.count(".") == 1, "entry must be a single sentence"

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
