import os
from pathlib import Path

ENTRY = 'Boil 2 minutes, drain, toss 90 seconds in 10g sesame oil and 5g chili crisp; top with a 45-second fried egg and 15g scallions — the yolk runs and it tastes restaurant-made.'

assert len(ENTRY) <= 180 and ENTRY.count('.') == 1, 'entry must be a single sentence of <=180 chars'

OUTPUT_PATH = Path("/output/entry.txt")

def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)

if __name__ == "__main__":
    main()
